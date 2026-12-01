// 등록원부 실시간 정보조회 응답 → 서비스용 데이터 구조로 정리

export const OPS = {
  '10': { op: 'getPatentRegisterHistory', kind: '특허' },
  '20': { op: 'getUtilityModelHistory', kind: '실용신안' },
  '30': { op: 'getDesignHistory', kind: '디자인' },
  '40': { op: 'getMarkHistory', kind: '상표' },
};

// "10-1669934", "101669934", "1016699340000" → "1016699340000"
export function toRgstNo(input) {
  const d = String(input || '').replace(/\D/g, '');
  if (/^(10|20|30|40)\d{7}$/.test(d)) return d + '0000';
  if (/^(10|20|30|40)\d{11}$/.test(d)) return d;
  return null;
}
export const displayNo = r => `${r.slice(0, 2)}-${r.slice(2, 9)}`;

// 응답 뒤에 내용이 중복으로 붙어 오는 경우가 있어, 앞쪽의 완전한 JSON 객체만 잘라 파싱
export function parseLoose(text) {
  try { return JSON.parse(text); } catch { /* fall through */ }
  const start = text.indexOf('{');
  if (start < 0) throw new Error('JSON 응답이 아닙니다');
  let depth = 0, inStr = false, esc = false;
  for (let i = start; i < text.length; i++) {
    const c = text[i];
    if (inStr) {
      if (esc) esc = false;
      else if (c === '\\') esc = true;
      else if (c === '"') inStr = false;
      continue;
    }
    if (c === '"') inStr = true;
    else if (c === '{') depth++;
    else if (c === '}' && --depth === 0) return JSON.parse(text.slice(start, i + 1));
  }
  throw new Error('응답 JSON이 완결되지 않았습니다');
}

const arr = x => (Array.isArray(x) ? x : x ? [x] : []);
// 값이 전부 null인 빈 항목(실시권 없음 등) 제거
const real = o => o && typeof o === 'object' && Object.values(o).some(v => v !== null && v !== '');
const ymd = s => (s && /^\d{8}$/.test(String(s).trim()) ? `${s.slice(0, 4)}-${s.slice(4, 6)}-${s.slice(6, 8)}` : null);
const trim = v => (typeof v === 'string' ? v.trim() : v);

function addYears(iso, n) {
  const [y, m, d] = iso.split('-').map(Number);
  return new Date(Date.UTC(y + n, m - 1, d)).toISOString().slice(0, 10);
}
function addMonths(iso, n) {
  const [y, m, d] = iso.split('-').map(Number);
  return new Date(Date.UTC(y, m - 1 + n, d)).toISOString().slice(0, 10);
}

export function normalize(items, prefix, today = new Date().toISOString().slice(0, 10)) {
  const it = Object.fromEntries(Object.entries(items || {}).map(([k, v]) => [k.trim(), v]));
  const rgstDate = ymd(it.rgstDate);
  const expiry = ymd(it.cndrtExptnDate);

  const owners = arr(it.owner ?? it.utilityModelOwner).filter(real).map(o => ({
    name: trim(o.ownerName),
    cause: trim(o.ownerRgstCsName),
    reason: trim(o.ownerRgstCsReason),
    date: ymd(o.ownerRgstCsDate),
    final: o.finalOwnerYn === 'Y',
  }));
  let currentOwners = owners.filter(o => o.final).map(o => o.name);
  if (!currentOwners.length && owners.length) currentOwners = [owners[owners.length - 1].name];

  const events = arr(it.right).filter(real).map(r => {
    const e = {};
    for (const [k, v] of Object.entries(r)) e[k.trim()] = trim(v);
    return { name: e.rgstCsName, date: ymd(e.rgstCsDate), reason: e.rgstCsReason, purpose: e.rgstCsPupos };
  }).sort((a, b) => (a.date || '').localeCompare(b.date || ''));

  // 소멸 → 회복 → 소멸 순서를 따라가 마지막 상태를 판정
  let lapsed = null;
  for (const e of events) {
    if (/회복/.test(e.name || '')) lapsed = null;
    else if (/소멸/.test(e.name || '')) lapsed = { date: e.date, reason: e.reason };
  }
  if (!lapsed && expiry && expiry < today) lapsed = { date: expiry, reason: '존속기간 만료' };

  const lic = (list, type, p) => arr(list).filter(real).map(l => ({
    type,
    who: trim(l[p + 'PsnNm']),
    cause: trim(l[p + 'RgstCsNm']),
    region: trim(l[p + 'RgnLcns']),
    scope: trim(l[p + 'ContLcns']),
    from: ymd(l[p + 'StartDate']),
    to: ymd(l[p + 'EndDate']),
  }));
  const licenses = [...lic(it.elsLcnsList, '전용실시권', 'elsLcns'), ...lic(it.noelsLcnsList, '통상실시권', 'noelsLcns')];
  const pledges = events.filter(e => /질권/.test(e.name || '') || /질권/.test(e.reason || ''));

  const pays = arr(it.pay).filter(real).map(p => {
    const q = {};
    for (const [k, v] of Object.entries(p)) q[k.trim()] = v;
    return { from: Number(q.statAnnl), to: Number(q.lastAnnl), date: ymd(String(q.payDate || '').trim()), amount: Number(q.payAmount) || null };
  });
  const lastAnnl = pays.reduce((m, p) => Math.max(m, p.to || 0), 0) || null;

  // 다음 납부기한: 특허·실용·디자인은 등록일 + 납부완료 연차, 상표는 존속기간 만료일(갱신)
  let nextDue = null;
  if (prefix === '40') nextDue = expiry;
  else if (rgstDate && lastAnnl) {
    nextDue = addYears(rgstDate, lastAnnl);
    if (expiry && nextDue >= expiry) nextDue = null;
  }
  const graceEnd = nextDue && prefix !== '40' ? addMonths(nextDue, 6) : null;

  return {
    title: trim(it.title) || null,
    kind: OPS[prefix]?.kind,
    rgstDate, expiry,
    applDate: ymd(it.applDate), applNo: trim(it.applNo),
    owners, currentOwners, events, lapsed, licenses, pledges,
    pays, lastAnnl, nextDue, graceEnd,
  };
}

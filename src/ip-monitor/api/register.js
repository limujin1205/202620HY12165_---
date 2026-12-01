// GET /api/register?no=10-1669934
// 공공데이터포털 '지식재산처 등록원부 실시간 정보 조회' 프록시. 인증키는 환경변수 SERVICE_KEY에만 둡니다.
import { OPS, toRgstNo, displayNo, parseLoose, normalize } from '../lib/normalize.js';

const BASE = 'https://apis.data.go.kr/1430000/PttRgstRtInfoInqSvc';

export default async function handler(req, res) {
  res.setHeader('Cache-Control', 'no-store');
  const key = process.env.SERVICE_KEY;
  if (!key) return res.status(500).json({ ok: false, error: '서버에 SERVICE_KEY 환경변수가 없습니다.' });

  const rgstNo = toRgstNo(req.query.no);
  if (!rgstNo) return res.status(400).json({ ok: false, error: '등록번호는 10·20·30·40으로 시작하는 9자리(예: 10-1669934)여야 합니다.' });
  const prefix = rgstNo.slice(0, 2);

  const url = `${BASE}/${OPS[prefix].op}?serviceKey=${encodeURIComponent(key)}&type=json&rgstNo=${rgstNo}`;
  let text;
  try {
    const r = await fetch(url, { signal: AbortSignal.timeout(15000) });
    text = await r.text();
  } catch (e) {
    return res.status(502).json({ ok: false, error: '공공데이터포털에 연결하지 못했습니다. 잠시 후 다시 시도하세요.' });
  }

  let body;
  try { body = parseLoose(text); } catch (e) {
    return res.status(502).json({ ok: false, error: '응답을 해석하지 못했습니다.', detail: text.slice(0, 300) });
  }

  // 포털 공통 오류 (인증키 미등록, 호출 한도 초과 등)
  const head = body?.OpenAPI_ServiceResponse?.cmmMsgHeader;
  if (head) return res.status(502).json({ ok: false, error: `포털 오류 ${head.returnReasonCode}: ${head.returnAuthMsg || head.errMsg}` });

  if (body.resultCode !== '000') {
    const msg = body.resultCode === '001' ? '해당 등록번호의 원부 데이터가 없습니다.' : `기관 오류 ${body.resultCode}: ${body.resultMsg}`;
    return res.status(404).json({ ok: false, error: msg });
  }

  return res.status(200).json({
    ok: true,
    rgstNo,
    no: displayNo(rgstNo),
    fetchedAt: new Date().toISOString(),
    data: normalize(body.items, prefix),
  });
}

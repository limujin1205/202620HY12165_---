// 실제 응답(10-1669934)을 재구성한 샘플로 파서·판정 로직 확인. 실행: npm test
import assert from 'node:assert/strict';
import { parseLoose, normalize, toRgstNo } from '../lib/normalize.js';

const sample = `{"resultCode":"000","resultMsg":"REQUEST_SUCCESS","items":{"rgstNo":"1016699340000","rgstDate":"20161021","opnDate":"20151027","opnNo":"1020150120079","applNo":"1020140045797","applDate":"20140417","pubNo":null,"pubDate":"20161109","claimCount":"10","title":"장구형 파란색 분출 호안블록과 페쇄형 호안구축공법","cndrtExptnDate":"20340417","lastDspst":"등록결정(일반)","pay":[{"statAnnl":1,"lastAnnl":3,"payDate":"20161021" ,"payAmount":77050},{"statAnnl":4,"lastAnnl":4,"payDate":"20200720","payAmount":520000},{"statAnnl":5,"lastAnnl":5,"payDate":"20210415","payAmount ":306800},{"statAnnl":6,"lastAnnl":6,"payDate":"20211025","payAmount":267800},{"statAnnl":7,"lastAnnl":7,"payDate":"20221006","payAmount":480000}] ,"owner":[{"ownerName":"김용화","ownerRgstCsName":null,"ownerRgstCsReason":null,"ownerRgstCsDate":"20161021","finalOwnerYn":"N"},{"ownerName":"성상호","ownerRgstCsName":"양도","ownerRgstCsReason":"권리의 전이전등록","ownerRgstCsDate":"20170304","finalOwnerYn":"Y"}],"right":[{"rgstCsName":"설정등록","rgstCsDate":"20161021","rgstCsReason":null,"rgstCsPupos":null},{"rgstCsName":"소멸 등록","rgstCsDate":"20200720","rgstCsReason":"등록료불납","rgstCsPupos":null},{"rgstCsName":"회복등록","rgstCsDate":"20200720","rgstCsReason":"회복","rgstCsPupos":"특허법 제81조의3의 규정에 의한 회복"},{"rgstCsName":"소멸등록","rgstCsDate":"20240801","rgstCsReason":"등록료불납","rgstCsPupos ":null}],"elsLcnsList":[{"elsLcnsRkNo":null,"elsLcnsPsnNm":null,"elsLcnsStartDate":null}],"noelsLcnsList":[{"noelsLcnsRkNo":null,"noelsLcnsPsnNm":null}]},"totalCount":1}"rgstCsReason":"회복","rgstCsPupos":"중복 꼬리"},{"rgstCsName":"소멸등록"}],"totalCount":1}`;

const body = parseLoose(sample);
assert.equal(body.resultCode, '000');
const d = normalize(body.items, '10', '2026-11-25');

assert.deepEqual(d.currentOwners, ['성상호']);
assert.equal(d.owners.length, 2);
// 소멸(2020) → 회복(같은 날) → 소멸(2024): 정렬이 같은 날짜 순서를 유지해야 함
assert.deepEqual(d.lapsed, { date: '2024-08-01', reason: '등록료불납' });
assert.equal(d.licenses.length, 0, '값이 모두 null인 실시권 항목은 없음으로 처리');
assert.equal(d.lastAnnl, 7);
assert.equal(d.nextDue, '2023-10-21');
assert.equal(d.graceEnd, '2024-04-21');
assert.equal(d.expiry, '2034-04-17');

assert.equal(toRgstNo('10-1669934'), '1016699340000');
assert.equal(toRgstNo('1016699340000'), '1016699340000');
assert.equal(toRgstNo('50-1234567'), null);

// 포털 오류 응답도 그대로 파싱되는지
const err = parseLoose('{"OpenAPI_ServiceResponse":{"cmmMsgHeader":{"errMsg":"SERVICE_KEY_IS_NOT_REGISTERED_ERROR","returnReasonCode":"30"}}}');
assert.equal(err.OpenAPI_ServiceResponse.cmmMsgHeader.returnReasonCode, '30');

console.log('모든 테스트 통과');

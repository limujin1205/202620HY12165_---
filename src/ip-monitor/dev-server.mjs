// 배포 전 로컬 확인용 서버 (추가 설치 없음)
// 사용법: 같은 폴더의 .env 파일에 SERVICE_KEY=인증키 를 적고 → node dev-server.mjs → http://localhost:3000
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import handler from './api/register.js';

const dir = path.dirname(fileURLToPath(import.meta.url));
const envFile = path.join(dir, '.env');
if (fs.existsSync(envFile)) {
  for (const line of fs.readFileSync(envFile, 'utf8').split(/\r?\n/)) {
    const m = line.match(/^\s*([A-Z_]+)\s*=\s*(.*?)\s*$/);
    if (m && !process.env[m[1]]) process.env[m[1]] = m[2];
  }
}
if (!process.env.SERVICE_KEY) console.warn('⚠ SERVICE_KEY가 없습니다. .env 파일을 만들어 인증키를 넣으세요.');

const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json' };

http.createServer(async (req, res) => {
  const url = new URL(req.url, 'http://localhost');
  if (url.pathname === '/api/register') {
    const r = {
      setHeader: (k, v) => res.setHeader(k, v),
      status(c) { res.statusCode = c; return r; },
      json(b) { res.setHeader('Content-Type', 'application/json; charset=utf-8'); res.end(JSON.stringify(b)); },
    };
    return handler({ query: Object.fromEntries(url.searchParams) }, r);
  }
  const file = path.join(dir, 'public', url.pathname === '/' ? 'index.html' : path.normalize(url.pathname));
  if (!file.startsWith(path.join(dir, 'public')) || !fs.existsSync(file)) { res.statusCode = 404; return res.end('Not found'); }
  res.setHeader('Content-Type', TYPES[path.extname(file)] || 'application/octet-stream');
  fs.createReadStream(file).pipe(res);
}).listen(3000, () => console.log('▶ http://localhost:3000 에서 확인하세요 (종료: Ctrl+C)'));

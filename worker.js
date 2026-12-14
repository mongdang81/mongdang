// 쭈니쌤의 웹앱 아카이브: 정적 파일은 그대로 보여 주고, 게임 설정(접속 비밀번호, 교사 PIN)만 저장 공간(KV)에 보관해요.
// 비밀번호와 PIN은 해시로만 저장하고, 화면에 보여 줄 접속 비밀번호만 따로 저장해요(교사 PIN으로 확인한 사람에게만 보여 줘요).
//
// API (게임마다 /api/<게임 이름>/...)
//   GET  /api/jsa-set/status          → { ver }           지금 비밀번호의 버전(학생 기기가 바뀌었는지 확인)
//   POST /api/jsa-set/enter  {pw}     → { ok, ver }       학생 입장
//   POST /api/jsa-set/pin    {pin}    → { ok }            교사 PIN 확인
//   POST /api/jsa-set/teacher {pin}   → { ok, access }    교사 화면: 지금 접속 비밀번호 보기
//   POST /api/jsa-set/save {pin, access, newPin} → { ok, ver }  교사 화면: 비밀번호·PIN 바꾸기

const GAMES = {
  'jsa-set': { access: 'jsa2000', pin: '7272' }, // 처음 값 (교사 화면에서 바꾸면 저장 공간 값이 우선)
  'colorful-wedding': { access: 'wedding2014', pin: '7272' },
};

const norm = (v) => String(v || '').normalize('NFC').replace(/\s+/g, '').toLowerCase();

async function sha(text) {
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(text));
  return [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, '0')).join('');
}

const json = (data, status = 200) => new Response(JSON.stringify(data), {
  status,
  headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' },
});

async function load(env, game) {
  const raw = env.SETTINGS ? await env.SETTINGS.get(`game:${game}`) : null;
  if (raw) return JSON.parse(raw);
  const d = GAMES[game];
  return {
    access: d.access,
    accessHash: await sha(`${game}:access:${norm(d.access)}`),
    pinHash: await sha(`${game}:pin:${norm(d.pin)}`),
  };
}

async function api(request, env, game, action) {
  if (!GAMES[game]) return json({ error: 'unknown game' }, 404);
  const cfg = await load(env, game);
  const ver = cfg.accessHash.slice(0, 16);
  if (action === 'status' && request.method === 'GET') return json({ ver });
  if (request.method !== 'POST') return json({ error: 'method' }, 405);
  let body = {};
  try { body = await request.json(); } catch (e) { return json({ error: 'bad json' }, 400); }
  const pinOk = async () => (await sha(`${game}:pin:${norm(body.pin)}`)) === cfg.pinHash;

  if (action === 'enter') {
    const ok = (await sha(`${game}:access:${norm(body.pw)}`)) === cfg.accessHash;
    if (!ok) await new Promise((r) => setTimeout(r, 400)); // 마구 넣어 보기를 조금 늦춰요
    return json(ok ? { ok, ver } : { ok });
  }
  if (action === 'pin') {
    const ok = await pinOk();
    if (!ok) await new Promise((r) => setTimeout(r, 400));
    return json({ ok });
  }
  if (action === 'teacher') {
    if (!(await pinOk())) { await new Promise((r) => setTimeout(r, 400)); return json({ ok: false }); }
    return json({ ok: true, access: cfg.access, ver, saved: !!env.SETTINGS });
  }
  if (action === 'save') {
    if (!(await pinOk())) return json({ ok: false, error: 'pin' });
    if (!env.SETTINGS) return json({ ok: false, error: 'no-store' });
    const access = String(body.access || '').trim().slice(0, 20);
    if (!norm(access)) return json({ ok: false, error: 'empty' });
    const next = {
      access,
      accessHash: await sha(`${game}:access:${norm(access)}`),
      pinHash: norm(body.newPin) ? await sha(`${game}:pin:${norm(String(body.newPin).slice(0, 8))}`) : cfg.pinHash,
    };
    await env.SETTINGS.put(`game:${game}`, JSON.stringify(next));
    return json({ ok: true, ver: next.accessHash.slice(0, 16) });
  }
  return json({ error: 'unknown action' }, 404);
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const m = url.pathname.match(/^\/api\/([a-z0-9-]+)\/([a-z]+)$/);
    if (m) return api(request, env, m[1], m[2]);
    return env.ASSETS.fetch(request);
  },
};

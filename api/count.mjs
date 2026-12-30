// Adds one to a total. That is all it does.
// It takes "open" or the number of a card (1 to 10) and refuses the rest. It reads no address, no cookie and no header,
// and keeps no line per visit: the store holds one row called "aura" with eleven numbers.
// Without the store's two keys in the Vercel settings it answers and does nothing.
const NAMES = ['code', 'design', 'story', 'content', 'game', 'ask', 'study', 'system', 'learn', 'write'];

export function field(text) {
  if (text === 'open') return 'open';
  return /^([1-9]|10)$/.test(text) ? NAMES[text - 1] : null;
}

export async function POST(request) {
  const done = status => new Response(null, { status, headers: { 'cache-control': 'no-store' } });
  const what = field(await request.text());
  if (!what) return done(400);
  const url = process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL;
  const key = process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN;
  if (!url || !key) return done(204);
  try {
    const r = await fetch(url, { method: 'POST', headers: { authorization: 'Bearer ' + key }, body: JSON.stringify(['HINCRBY', 'aura', what, 1]), signal: AbortSignal.timeout(3000) });
    // 200 says that the store has counted it, 502 that it has not. The total itself is not given out
    return done(r.ok && Number.isInteger((await r.json()).result) ? 200 : 502);
  } catch {
    return done(502);
  }
}

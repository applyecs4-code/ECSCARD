// Admin > Media & alerts: error alerts, image upload, reviews.
import { sb, must, getSetting, setSetting, sendMail } from './core.mjs';

// Saves the problem for the admin panel; also sends it to ALERT_WEBHOOK_URL (works when email is down) and by email.
export async function alertAdmin(title, detail = '', { email = true } = {}) {
  try {
    const list = await getSetting('alerts', []);
    const recent = list[0] && list[0].title === title && Date.now() - Date.parse(list[0].at) < 6e5; // no flood
    await setSetting('alerts', [{ at: new Date().toISOString(), title, detail: String(detail).slice(0, 300) }, ...list].slice(0, 100));
    if (recent) return;
    const text = `Apply ECS alert: ${title} - ${String(detail).slice(0, 300)}`;
    if (process.env.ALERT_WEBHOOK_URL) await fetch(process.env.ALERT_WEBHOOK_URL, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ text, content: text }), signal: AbortSignal.timeout(5000) });
    const to = await getSetting('notify', '');
    if (email && to) await sendMail({ to, subject: 'ALERT: ' + title, html: `<p>${text.replace(/</g, '&lt;')}</p>` });
  } catch (e) { console.error('alert failed:', e.message); }
}

const TYPES = [['jpg', 'image/jpeg', (b) => b[0] === 0xff && b[1] === 0xd8], ['png', 'image/png', (b) => b.subarray(1, 4).toString() === 'PNG'], ['webp', 'image/webp', (b) => b.subarray(8, 12).toString() === 'WEBP']];
export async function uploadImage({ name, data }) {
  const buf = Buffer.from(String(data || '').split(',').pop(), 'base64'), t = TYPES.find((x) => x[2](buf));
  if (!t || buf.length > 2e6) throw new Error('Sirf JPG, PNG ya WebP, 2 MB tak.');
  await sb().storage.createBucket('site-images', { public: true }); // already exists = ignored
  const file = `${Date.now()}-${String(name).toLowerCase().replace(/\.[a-z0-9]+$/, '').replace(/[^a-z0-9]+/g, '-').slice(0, 60)}.${t[0]}`;
  must(await sb().storage.from('site-images').upload(file, buf, { contentType: t[1] }));
  return sb().storage.from('site-images').getPublicUrl(file).data.publicUrl;
}
export async function saveReviews(list) {
  await setSetting('reviews', (Array.isArray(list) ? list : []).slice(0, 200).map((r) => ({
    name: String(r.name || '').trim().slice(0, 60), rating: Math.max(1, Math.min(5, Math.round(+r.rating) || 5)),
    text: String(r.text || '').trim().slice(0, 500), on: !!r.on,
  })).filter((r) => r.name && r.text));
}

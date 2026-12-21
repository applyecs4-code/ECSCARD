// Daily Vercel cron: emails customers N days before their test date. Needs env CRON_SECRET.
import { sb, must, esc, getSetting, setSetting, sendMail } from '../lib/core.mjs';

async function handler(req) {
  const s = process.env.CRON_SECRET;
  if (!s || req.headers.get('authorization') !== `Bearer ${s}`) return new Response('Unauthorized', { status: 401 });
  const cfg = await getSetting('reminder', { on: false, days: 2 });
  if (!cfg.on) return new Response('off');
  const day = new Date(Date.now() + cfg.days * 864e5).toLocaleDateString('en-CA', { timeZone: 'Europe/London' }); // YYYY-MM-DD
  const [y, m, d] = day.split('-');
  const rows = must(await sb().from('bookings').select('id,full_name,email,test_type,centre,test_date,test_time,status').in('test_date', [day, `${d}/${m}/${y}`]));
  const done = await getSetting('reminded', []);
  let sent = 0;
  for (const b of rows) {
    const key = `${b.id}:${day}`;
    if (!b.email || done.includes(key) || /cancel/i.test(b.status)) continue;
    const ok = await sendMail({ to: b.email, subject: `Reminder: your test on ${d}/${m}/${y}`,
      html: `<p>Hello ${esc(b.full_name)},</p><p>This is a reminder of your ${esc(b.test_type || 'test')} on <b>${d}/${m}/${y}</b> ${esc(b.test_time || '')} at ${esc(b.centre || 'your chosen centre')}.</p><p>Apply ECS</p>` });
    if (ok !== false) { done.push(key); sent++; await setSetting('reminded', done.slice(-2000)); }
  }
  return new Response('sent ' + sent);
}
export default { fetch: handler };

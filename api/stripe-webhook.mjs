// POST /api/stripe-webhook  - Stripe -> "checkout.session.completed".
// Saves every PAID order in Admin > Enquiries (subject "Stripe payment") and emails the team.
// Setup: Stripe > Developers > Webhooks > add endpoint https://<your-site>/api/stripe-webhook, events checkout.session.completed
//        and checkout.session.async_payment_succeeded,
//        then put the signing secret (whsec_...) in Vercel env STRIPE_WEBHOOK_SECRET and redeploy.
import crypto from 'node:crypto';
import { sb, must, esc, notifyEmails, sendMail, logAction } from '../lib/core.mjs';

function verify(raw, header, secret) {
  const parts = String(header || '').split(',').map((kv) => kv.trim().split('='));
  const t = Number(parts.find(([k]) => k === 't')?.[1]);
  if (!t || Math.abs(Date.now() / 1000 - t) > 300) return false;
  const good = Buffer.from(crypto.createHmac('sha256', secret).update(`${t}.${raw}`).digest('hex'));
  // Stripe sends several v1 signatures while a signing secret is being rotated
  return parts.some(([k, v]) => k === 'v1' && v && Buffer.byteLength(v) === good.length && crypto.timingSafeEqual(Buffer.from(v), good));
}

async function handler(req) {
  if (req.method !== 'POST') return new Response('Method not allowed', { status: 405 });
  const secret = process.env.STRIPE_WEBHOOK_SECRET;
  if (!secret) { console.error('STRIPE_WEBHOOK_SECRET not set'); return new Response('Not configured', { status: 500 }); }
  const raw = await req.text();
  if (!verify(raw, req.headers.get('stripe-signature'), secret)) return new Response('Bad signature', { status: 400 });
  let ev; try { ev = JSON.parse(raw); } catch { return new Response('Bad body', { status: 400 }); }
  if (!['checkout.session.completed', 'checkout.session.async_payment_succeeded'].includes(ev.type)) return new Response('ignored', { status: 200 });
  const s = ev.data?.object || {};
  if (s.payment_status && s.payment_status !== 'paid') return new Response('not paid', { status: 200 });
  const m = s.metadata || {};
  const amount = ((Number(s.amount_total) || 0) / 100).toFixed(2);
  const email = s.customer_email || s.customer_details?.email || '';
  const message = `PAID £${amount}\nCandidate: ${m.candidate || ''}\nPhone: ${m.phone || ''}\nCourses: ${m.courses || ''}\nStripe session: ${s.id || ''}`;
  // Stripe can deliver the same event more than once. If saving fails, answer 500 so that Stripe retries.
  try {
    if (s.id && must(await sb().from('enquiries').select('id').eq('subject', 'Stripe payment').ilike('message', `%${s.id}%`).limit(1)).length) return new Response('already recorded', { status: 200 });
    must(await sb().from('enquiries').insert({ name: m.candidate || email, email, phone: m.phone || '', subject: 'Stripe payment', message }));
  } catch (e) { console.error('webhook save:', e.message); await (await import('../lib/extras.mjs')).alertAdmin('Paid order was not saved', e.message); return new Response('Could not save, please retry', { status: 500 }); }
  await sendMail({ to: await notifyEmails(), subject: `Stripe payment £${amount} - ${m.candidate || email}`, replyTo: email,
    html: `<h2>Payment received</h2><p>${esc(message).replace(/\n/g, '<br>')}</p>` });
  await logAction('stripe_paid', `${s.id} £${amount}`);
  return new Response('ok', { status: 200 });
}
export default { fetch: handler };

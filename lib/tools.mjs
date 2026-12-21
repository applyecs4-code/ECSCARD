// Admin > Shop & SEO: prices, coupons, redirects, page SEO, reminders.
import courses from './courses.generated.mjs';
import { getSetting, setSetting } from './core.mjs';

const clean = (v, n) => String(v ?? '').replace(/[\r\n]+/g, ' ').trim().slice(0, n);
const PATH = /^\/(?!\/)[A-Za-z0-9._\/-]*$/;

export async function liveCourses() {
  const o = await getSetting('course_edits', {});
  return courses.map((c) => ({ ...c, on: true, ...o[c.id] }));
}
export async function findCoupon(code) {
  const c = (await getSetting('coupons', [])).find((x) => x.code === clean(code, 30).toUpperCase());
  return c && (!c.expires || c.expires >= new Date().toISOString().slice(0, 10)) ? c : null;
}
export async function toolsData() {
  return { courses: await liveCourses(), coupons: await getSetting('coupons', []), redirects: await getSetting('redirects', []),
    seo: await getSetting('page_seo', {}), reminder: await getSetting('reminder', { on: false, days: 2 }), canPublish: !!process.env.VERCEL_DEPLOY_HOOK };
}
export async function toolsSave(d) {
  const v = d.value;
  if (d.section === 'courses') {
    const out = {};
    for (const c of courses) {
      const e = v?.[c.id]; if (!e) continue;
      const price = Number(e.price), name = clean(e.name, 120) || c.name;
      if (!(price > 0 && price < 10000)) throw new Error('Price galat hai: ' + c.name);
      if (price !== c.price || name !== c.name || !e.on) out[c.id] = { price, name, on: !!e.on };
    }
    await setSetting('course_edits', out);
  } else if (d.section === 'coupons') {
    await setSetting('coupons', String(v).split('\n').filter((l) => l.trim()).map((l) => {
      const [code, pct, expires = ''] = l.split(',').map((x) => x.trim()), percent = Number(pct);
      if (!/^[A-Za-z0-9_-]{3,30}$/.test(code) || !(percent >= 1 && percent <= 90) || (expires && !/^\d{4}-\d\d-\d\d$/.test(expires))) throw new Error('Coupon line galat hai: ' + l);
      return { code: code.toUpperCase(), percent, expires };
    }));
  } else if (d.section === 'redirects') {
    await setSetting('redirects', String(v).split('\n').filter((l) => l.trim()).map((l) => {
      const [from, to] = l.split(',').map((x) => x.trim());
      if (!PATH.test(from) || !PATH.test(to || '') || from === to || from === '/' || /^\/(admin|api)/.test(from)) throw new Error('Redirect line galat hai: ' + l);
      return { from: from.replace(/(\.html|\/)$/, ''), to };
    }));
  } else if (d.section === 'seo') {
    const slug = clean(v.slug, 200).replace(/^\/+|\.html$/g, '');
    if (!/^[A-Za-z0-9_\/-]+$/.test(slug)) throw new Error('Page name galat hai.');
    const all = await getSetting('page_seo', {}), e = { title: clean(v.title, 70), desc: clean(v.desc, 170), h1: clean(v.h1, 120) };
    if (e.title || e.desc || e.h1) all[slug] = e; else delete all[slug];
    await setSetting('page_seo', all);
  } else if (d.section === 'reminder') {
    await setSetting('reminder', { on: !!v.on, days: Math.max(1, Math.min(14, Math.floor(+v.days) || 2)) });
  } else throw new Error('Bad section');
}

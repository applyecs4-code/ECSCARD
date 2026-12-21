// Runs on every Vercel deploy (buildCommand in vercel.json):
//  1. copies site/ -> dist/ and admin-ui/ -> dist/admin/
//  2. adds <link rel="stylesheet" href="/site-custom.css"> to every root .html page (Design feature hook)
//  3. writes dist/admin/pages-index.json (list of pages for Admin > Pages)
//  4. writes lib/courses.generated.mjs from site/courses-data.js (server-side price list for /api/create-checkout-session)
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SRC = path.join(root, 'site'), UI = path.join(root, 'admin-ui'), OUT = path.join(root, 'dist');
const PARTIALS = ['header', 'footer'];
const PROTECTED = ['index', 'header', 'footer'];
const TAG = '<link rel="stylesheet" href="/site-custom.css">';
const TRACK = '<script src="/consent.js" defer></script>'; // shows cookie banner; loads /track.js (Admin > Cart / Live) only after Accept

fs.rmSync(OUT, { recursive: true, force: true });
fs.cpSync(SRC, OUT, { recursive: true });
fs.cpSync(UI, path.join(OUT, 'admin'), { recursive: true });

// Admin > Shop & SEO: title / description / heading overrides, written into the HTML at build time
let seo = {};
try {
  const { SUPABASE_URL: u, SUPABASE_SERVICE_KEY: k } = process.env;
  if (u && k) { const r = await fetch(`${u}/rest/v1/settings?key=eq.page_seo&select=value`, { headers: { apikey: k, Authorization: `Bearer ${k}` } }); if (r.ok) seo = (await r.json())[0]?.value || {}; }
} catch (e) { console.error('page seo skipped:', e.message); }
const x = (t) => String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');

const pages = [];
const blogDir = path.join(OUT, 'blog');
const blogFiles = fs.existsSync(blogDir) ? fs.readdirSync(blogDir).map((f) => 'blog/' + f) : [];
for (const f of [...fs.readdirSync(OUT), ...blogFiles]) {
  if (!f.endsWith('.html')) continue;
  const slug = f === 'blog/index.html' ? 'blog' : f.slice(0, -5), file = path.join(OUT, f);
  if (PARTIALS.includes(slug)) continue;
  let html = fs.readFileSync(file, 'utf8');
  const m = html.slice(0, 6000).match(/<title>([\s\S]*?)<\/title>/i);
  pages.push({ slug, type: f.startsWith('blog/') ? 'blog' : 'page', title: m ? m[1].replace(/\s+/g, ' ').trim() : '', locked: PROTECTED.includes(slug) });
  let changed = false;
  if (!html.includes('site-custom.css') && /<\/head>/i.test(html)) { html = html.replace(/<\/head>/i, `${TAG}\n</head>`); changed = true; }
  if (!html.includes('/consent.js') && /<\/head>/i.test(html)) { html = html.replace(/<\/head>/i, `${TRACK}\n</head>`); changed = true; }
  const card = `img/blog/${slug.slice(5)}-guide.webp`;
  if (slug.startsWith('blog/') && fs.existsSync(path.join(OUT, card)) && !html.includes(card)) {
    const alt = ((html.match(/<h1[^>]*>([\s\S]*?)<\/h1>/i) || [])[1] || '').replace(/<[^>]+>/g, '').replace(/"/g, '&quot;').trim();
    const img = `<img src="/${card}" alt="${alt}" width="1200" height="630" loading="lazy" decoding="async" style="max-width:100%;height:auto;border-radius:10px">\n`;
    const next = html.replace(/<h2[\s>]/i, (h) => img + h);
    if (next !== html) { html = next; changed = true; }
  }
  const NO_BUTTONS = /^(index|cart|checkout|book|contact|about|success|cancel|thank|privacy|terms|cookie|refund|404)/; // not service pages
  if (!NO_BUTTONS.test(slug) && slug !== 'blog' && !html.includes('/blog-buttons.js') && /<\/head>/i.test(html)) { html = html.replace(/<\/head>/i, '<script src="/blog-buttons.js" defer></script>\n</head>'); changed = true; }
  if (!html.includes('/announce.js') && /<\/head>/i.test(html)) { html = html.replace(/<\/head>/i, '<script src="/announce.js" defer></script>\n</head>'); changed = true; }
  const o = seo[slug];
  if (o) {
    if (o.title) html = html.replace(/<title>[\s\S]*?<\/title>/i, () => `<title>${x(o.title)}</title>`);
    if (o.desc) html = html.replace(/(<meta\s+name="description"\s+content=")[^"]*"/i, (_, a) => `${a}${x(o.desc)}"`);
    if (o.h1) html = html.replace(/(<h1[^>]*>)[\s\S]*?(<\/h1>)/i, (_, a, b) => a + x(o.h1) + b);
    changed = true;
  }
  const PD = /(<script[^>]*src="\/?courses-data\.js"[^>]*><\/script>)/i;
  if (PD.test(html) && !html.includes('price-patch.js')) { html = html.replace(PD, '$1<script src="/admin-api/price-patch.js"></script>'); changed = true; }
  if (slug === 'index' && !html.includes('/reviews.js')) { html = html.replace(/<\/head>/i, '<script src="/reviews.js" defer></script>\n</head>'); changed = true; }
  if (changed) fs.writeFileSync(file, html);
}
pages.sort((a, b) => a.slug.localeCompare(b.slug));
fs.writeFileSync(path.join(OUT, 'admin', 'pages-index.json'), JSON.stringify(pages));
console.log(`build ok: ${pages.length} pages indexed`);

// ---- server-side course price list (never trust prices sent by the browser) ----
try {
  const src = fs.readFileSync(path.join(SRC, 'courses-data.js'), 'utf8');
  const win = {};
  new Function('window', src)(win);
  const list = (win.ECS_COURSES || []).map((c) => ({ id: String(c.id), name: String(c.name), type: String(c.type || ''), price: Number(c.price) }));
  fs.writeFileSync(path.join(root, 'lib', 'courses.generated.mjs'), `// AUTO-GENERATED by scripts/build.mjs from site/courses-data.js - do not edit\nexport default ${JSON.stringify(list)};\n`);
  console.log(`courses ok: ${list.length} courses for checkout`);
} catch (e) { console.error('courses-data.js could not be parsed:', e.message); process.exit(1); }

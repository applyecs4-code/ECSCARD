// Approved customer reviews (Admin > Media & alerts), shown above the footer on the home page.
(async () => {
  let list;
  try { const r = await fetch('/admin-api/reviews'); if (!r.ok) return; list = await r.json(); } catch { return; }
  if (!list.length) return;
  const s = document.createElement('section');
  s.style.cssText = 'max-width:1000px;margin:30px auto;padding:0 16px';
  const h = document.createElement('h2'); h.textContent = 'Customer reviews'; s.append(h);
  for (const r of list) {
    const q = document.createElement('blockquote'); q.style.cssText = 'margin:0 0 14px;padding:14px 16px;border-left:4px solid #005BAC;background:#f4f7fb;color:#222';
    const p = document.createElement('p'); p.textContent = r.text;
    const n = document.createElement('small'); n.textContent = `${'★'.repeat(r.rating)}${'☆'.repeat(5 - r.rating)} ${r.name}`;
    q.append(p, n); s.append(q);
  }
  const f = document.querySelector('#footer-container, footer');
  if (f) f.before(s); else document.body.append(s);
})();

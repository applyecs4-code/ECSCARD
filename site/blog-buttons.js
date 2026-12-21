// Booking buttons on blogs and service pages (separate switches). Controlled from Admin > Blog buttons.
(async () => {
  if (/^\/blog\/?(index)?(\.html)?$/.test(location.pathname)) return;
  const isBlog = location.pathname.startsWith('/blog/');
  let c;
  try { const r = await fetch('/admin-api/blog-buttons'); if (!r.ok) return; c = await r.json(); } catch { return; }
  const on = (c.buttons || []).filter((b) => (isBlog ? b.on : b.svc));
  if (!on.length) return;
  const box = () => {
    const d = document.createElement('div');
    d.style.cssText = 'display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:20px 0';
    if (c.note) { const p = document.createElement('strong'); p.style.flexBasis = '100%'; p.textContent = c.note; d.append(p); }
    for (const b of on) {
      const a = document.createElement('a');
      a.href = b.url; a.textContent = b.label;
      a.style.cssText = 'background:#005BAC;color:#fff;padding:11px 18px;border-radius:6px;text-decoration:none;font-weight:600';
      d.append(a);
    }
    return d;
  };
  const art = isBlog && (document.querySelector('article') || document.querySelector('main'));
  const h1 = document.querySelector('h1'), foot = document.querySelector('#footer-container, footer');
  const top = c.position !== 'bottom', bottom = c.position !== 'top';
  if (top) { if (art) art.before(box()); else if (h1) h1.after(box()); }
  if (bottom) { if (art) art.after(box()); else if (foot) foot.before(box()); else document.body.append(box()); }
})();

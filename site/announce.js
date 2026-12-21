// Site-wide announcement, controlled from Admin > Announcement.
(async () => {
  let a;
  try { const r = await fetch('/admin-api/announce'); if (!r.ok) return; a = await r.json(); } catch { return; }
  if (!a.on || !a.text) return;
  const d = document.createElement('div');
  d.style.cssText = 'background:#c8102e;color:#fff;text-align:center;padding:10px 14px;font:600 15px/1.5 Arial,sans-serif';
  d.textContent = a.text;
  if (a.url) { const l = document.createElement('a'); l.href = a.url; l.textContent = a.label || 'Learn more'; l.style.cssText = 'display:inline-block;margin-left:12px;background:#fff;color:#c8102e;padding:5px 12px;border-radius:5px;text-decoration:none'; d.append(l); }
  document.body.prepend(d);
})();

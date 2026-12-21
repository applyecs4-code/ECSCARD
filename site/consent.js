// Cookie / tracking consent. /track.js (live visitor + cart tracking, stores name/email/phone typed into forms)
// is loaded ONLY after the visitor clicks "Accept". Choice is remembered in localStorage (key ecs_consent).
(function () {
  var KEY = 'ecs_consent', v = null;
  try { v = localStorage.getItem(KEY); } catch (e) {}
  function load() {
    if (document.querySelector('script[data-ecs-track]')) return;
    var s = document.createElement('script'); s.src = '/track.js'; s.defer = true; s.setAttribute('data-ecs-track', '1'); document.head.appendChild(s);
  }
  if (v === 'yes') { load(); return; }
  if (v === 'no') return;
  function show() {
    var b = document.createElement('div');
    b.setAttribute('role', 'dialog'); b.setAttribute('aria-label', 'Cookie consent');
    b.style.cssText = 'position:fixed;left:0;right:0;bottom:0;z-index:99999;background:#1f2937;color:#fff;padding:14px 16px;font:14px/1.4 Arial,sans-serif;display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:center;box-shadow:0 -2px 10px rgba(0,0,0,.25)';
    b.innerHTML = '<span style="max-width:760px">We use optional cookies and local storage to see how the site is used and to remember your cart and form details. See our <a href="/privacy-policy" style="color:#9ecbff">Privacy Policy</a>.</span>';
    function btn(t, val, bg) {
      var x = document.createElement('button'); x.type = 'button'; x.textContent = t;
      x.style.cssText = 'border:0;border-radius:6px;padding:9px 16px;cursor:pointer;font-weight:600;background:' + bg + ';color:#fff';
      x.onclick = function () { try { localStorage.setItem(KEY, val); } catch (e) {} b.remove(); if (val === 'yes') load(); };
      return x;
    }
    b.appendChild(btn('Accept', 'yes', '#2e7d32')); b.appendChild(btn('Reject', 'no', '#6b7280'));
    document.body.appendChild(b);
  }
  if (document.body) show(); else document.addEventListener('DOMContentLoaded', show);
})();

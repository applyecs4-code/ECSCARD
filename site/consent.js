// Cookie / tracking consent. /track.js (live visitor + cart tracking, stores name/email/phone typed into forms)
// is loaded ONLY for visitors who clicked "Accept" earlier. The cookie banner has been removed.
(function () {
  var KEY = 'ecs_consent', v = null;
  try { v = localStorage.getItem(KEY); } catch (e) {}
  function load() {
    if (document.querySelector('script[data-ecs-track]')) return;
    var s = document.createElement('script'); s.src = '/track.js'; s.defer = true; s.setAttribute('data-ecs-track', '1'); document.head.appendChild(s);
  }
  if (v === 'yes') { load(); return; }
})();

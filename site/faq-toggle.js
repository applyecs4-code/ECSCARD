// FAQ accordion (moved out of inline <script> because the pages' CSP is script-src 'self')
(function () {
  "use strict";
  function init() {
    var qs = document.querySelectorAll(".faq-question");
    qs.forEach(function (q) {
      q.addEventListener("click", function () {
        var answer = this.nextElementSibling;
        document.querySelectorAll(".faq-answer").forEach(function (a) { if (a !== answer) a.classList.remove("active"); });
        if (answer) answer.classList.toggle("active");
      });
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();

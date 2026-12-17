(function () {
  // every page loads this script; give them all an icon so the browser does not ask the server for one
  try {
    var ic = document.createElement('link'); ic.rel = 'icon';
    ic.href = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%23101425'/%3E%3Ctext x='16' y='23' font-size='20' text-anchor='middle' fill='%235fe0c0' font-family='serif'%3E%CE%B6%3C/text%3E%3C/svg%3E";
    document.head.appendChild(ic);
  } catch (e) {}
  function setLang(l) {
    document.documentElement.setAttribute('data-lang', l);
    try { localStorage.setItem('riemann-course-lang', l); } catch (e) {}
    document.querySelectorAll('.langswitch button').forEach(function (b) {
      b.classList.toggle('active', b.dataset.lang === l);
    });
  }
  window.setLang = setLang;
  document.addEventListener('DOMContentLoaded', function () {
    var l = 'nl';
    try { l = localStorage.getItem('riemann-course-lang') || 'nl'; } catch (e) {}
    setLang(l);
    document.querySelectorAll('.langswitch button').forEach(function (b) {
      b.addEventListener('click', function () { setLang(b.dataset.lang); });
    });
  });
})();

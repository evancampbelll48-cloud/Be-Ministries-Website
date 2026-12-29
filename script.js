(function () {
  var y = document.getElementById('yr'); if (y) y.textContent = new Date().getFullYear();

  // Maps: show the address typed in the editor, and point "get directions" at it.
  document.querySelectorAll('.map-box').forEach(function (m) {
    var addr = m.getAttribute('data-address'); if (!addr) return;
    var q = encodeURIComponent(addr);
    var f = m.querySelector('iframe'); if (f) f.src = 'https://maps.google.com/maps?q=' + q + '&z=16&output=embed';
    var sec = m.closest('section');
    (sec ? sec.querySelectorAll('a.map-dir') : []).forEach(function (a) { a.href = 'https://www.google.com/maps/dir/?api=1&destination=' + q; });
  });

  // Program Times: highlight today's row.
  var today = ['sunday','monday','tuesday','wednesday','thursday','friday','saturday'][new Date().getDay()];
  var row = document.querySelector('.day[data-day="' + today + '"]'); if (row) row.classList.add('today');

  // Sport rows with no sign-up link yet stay plain text.
  document.querySelectorAll('a.sport').forEach(function (a) {
    if (!a.getAttribute('href')) { a.removeAttribute('href'); a.removeAttribute('target'); a.classList.add('no-link'); }
  });

  // Sermon player: paste any YouTube video link into the editor and it plays right on the page.
  function videoId(url) {
    var m = String(url || '').match(/(?:youtu\.be\/|[?&]v=|\/embed\/|\/live\/|\/shorts\/)([A-Za-z0-9_-]{11})/);
    return m ? m[1] : null;
  }
  // Sermon slots with no video link are hidden.
  document.querySelectorAll('.sermon-tile').forEach(function (t) {
    var a = t.querySelector('a.player'); if (!a || !a.getAttribute('href')) t.hidden = true;
  });
  document.querySelectorAll('.sermon-more').forEach(function (s) {
    if (!s.querySelector('.sermon-tile:not([hidden])')) s.hidden = true;
  });
  document.querySelectorAll('a.player').forEach(function (p) {
    var id = videoId(p.getAttribute('href'));
    if (!id) return;                         // a channel link just opens YouTube
        var img = p.querySelector('img');
    if (img) {
      var local = img.getAttribute('src');
      img.onerror = function () { img.onerror = null; img.src = local; };
      img.src = 'https://i.ytimg.com/vi/' + id + '/hqdefault.jpg';
    }
    p.addEventListener('click', function (e) {
      e.preventDefault();
      var box = document.createElement('div');
      box.className = 'player on';
      box.innerHTML = '<iframe src="https://www.youtube-nocookie.com/embed/' + id + '?autoplay=1&rel=0" title="Latest sermon" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen></iframe>';
      p.replaceWith(box);
    });
  });
})();

/* Church app box: hide empty store buttons; put the visitor's phone type first */
(function () {
  var band = document.querySelector('.app-band'); if (!band) return;
  var btns = band.querySelectorAll('.app-btn'), shown = 0;
  btns.forEach(function (a) { if (!a.getAttribute('href')) a.hidden = true; else shown++; });
  if (!shown) { band.hidden = true; return; }
  if (/android/i.test(navigator.userAgent)) { var an = band.querySelector('[data-store="android"]'); an.parentNode.insertBefore(an, an.parentNode.firstChild); }
})();

/* Mystery „Zwei Familien“: Karten antippen und in Gruppen legen. Keine Auflösung im Code, nichts wird gespeichert. */
(function () {
  'use strict';
  var vorrat = document.querySelector('.my-vorrat');
  var status = document.querySelector('.my-status');
  var gewaehlt = null;
  function melde(t) { status.textContent = t; }
  function waehle(k) {
    if (gewaehlt) gewaehlt.setAttribute('aria-pressed', 'false');
    gewaehlt = (gewaehlt === k) ? null : k;
    if (gewaehlt) { gewaehlt.setAttribute('aria-pressed', 'true'); melde('Karte ' + gewaehlt.dataset.nr + ' gewählt. Tippe jetzt auf eine Gruppe.'); }
    else melde('');
  }
  function sortiere() {
    // Vorrat bleibt in Kartenreihenfolge
    var karten = Array.prototype.slice.call(document.querySelectorAll('.my-karte')).sort(function (a, b) { return a.dataset.nr - b.dataset.nr; });
    karten.forEach(function (k) { if (k.parentNode === vorrat) vorrat.appendChild(k); });
  }
  function aktualisiere() {
    Array.prototype.forEach.call(document.querySelectorAll('.my-ziel'), function (z) {
      z.classList.toggle('my-hat', z.querySelector('.my-karte') !== null);
    });
  }
  document.addEventListener('click', function (e) {
    var karte = e.target.closest('.my-karte');
    var ziel = e.target.closest('.my-ziel');
    if (karte && karte.parentNode.classList.contains('my-inhalt') && !gewaehlt) {
      // Karte aus einer Gruppe zurück in den Stapel
      vorrat.appendChild(karte); sortiere(); aktualisiere(); melde('Karte ' + karte.dataset.nr + ' liegt wieder im Stapel.'); return;
    }
    if (karte && (karte.parentNode === vorrat || !gewaehlt)) { waehle(karte); return; }
    if ((ziel || karte) && gewaehlt) {
      var z = ziel || karte.closest('.my-ziel');
      if (!z) return;
      z.querySelector('.my-inhalt').appendChild(gewaehlt);
      gewaehlt.setAttribute('aria-pressed', 'false');
      var nr = gewaehlt.dataset.nr; gewaehlt = null;
      aktualisiere();
      var rest = vorrat.querySelectorAll('.my-karte').length;
      melde('Karte ' + nr + ' abgelegt. ' + (rest ? 'Noch ' + rest + ' im Stapel.' : 'Alle Karten sind abgelegt. Schreibe zu jeder Gruppe eine Überschrift.'));
    }
  });
  document.querySelector('.my-neu').addEventListener('click', function () {
    Array.prototype.forEach.call(document.querySelectorAll('.my-ziel .my-karte'), function (k) { vorrat.appendChild(k); });
    if (gewaehlt) { gewaehlt.setAttribute('aria-pressed', 'false'); gewaehlt = null; }
    sortiere(); aktualisiere(); melde('Alle Karten liegen wieder im Stapel.');
  });
}());

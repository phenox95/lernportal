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
    if (gewaehlt) { gewaehlt.setAttribute('aria-pressed', 'true'); melde('Hinweis ' + gewaehlt.dataset.nr + ' gewählt. Tippe jetzt auf eine Gruppe.'); }
    else melde('');
  }
  function sortiere() {
    // Vorrat bleibt in Kartenreihenfolge
    var karten = Array.prototype.slice.call(document.querySelectorAll('.my-karte')).sort(function (a, b) { return a.dataset.nr - b.dataset.nr; });
    karten.forEach(function (k) { if (k.parentNode === vorrat) vorrat.appendChild(k); });
  }
  function fortschritt() {
    var n = document.querySelectorAll('.my-ziel .my-karte').length, g = document.querySelectorAll('.my-karte').length;
    document.querySelector('.my-fuell').style.width = Math.round(100 * n / g) + '%';
    document.querySelector('.my-zaehler').textContent = n + ' von ' + g + ' Hinweisen geordnet';
    status.classList.toggle('my-fertig', n === g);
  }
  function aktualisiere() {
    fortschritt();
    Array.prototype.forEach.call(document.querySelectorAll('.my-ziel'), function (z) {
      z.classList.toggle('my-hat', z.querySelector('.my-karte') !== null);
    });
  }
  document.addEventListener('click', function (e) {
    var karte = e.target.closest('.my-karte');
    var ziel = e.target.closest('.my-ziel');
    if (karte && karte.parentNode.classList.contains('my-inhalt') && !gewaehlt) {
      // Karte aus einer Gruppe zurück in den Stapel
      vorrat.appendChild(karte); sortiere(); aktualisiere(); melde('Hinweis ' + karte.dataset.nr + ' liegt wieder im Stapel.'); return;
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
      melde('Hinweis ' + nr + ' abgelegt. ' + (rest ? 'Noch ' + rest + ' im Stapel.' : 'Alle Hinweise sind geordnet. Gebt jeder Gruppe eine Überschrift. Dann: Dein Bericht.'));
    }
  });
  document.querySelector('.my-neu').addEventListener('click', function () {
    Array.prototype.forEach.call(document.querySelectorAll('.my-ziel .my-karte'), function (k) { vorrat.appendChild(k); });
    if (gewaehlt) { gewaehlt.setAttribute('aria-pressed', 'false'); gewaehlt = null; }
    sortiere(); aktualisiere(); melde('Alle Hinweise liegen wieder im Stapel.');
  });
  // Echte Bilder (optional): Liegt bild-land-1.webp bzw. bild-land-2.webp im Ordner, ersetzt es die Zeichnung.
  Array.prototype.forEach.call(document.querySelectorAll('.my-bild[data-bild]'), function (box) {
    var img = new Image();
    img.onload = function () { var s = box.querySelector('svg'); if (s) s.replaceWith(img); };
    img.alt = box.dataset.alt; img.width = 1280; img.height = 720; img.src = box.dataset.bild;
  });
  // Urteil: Optionen aus den Gruppenüberschriften der SuS
  var optionen = document.querySelector('.my-optionen');
  var knopf = document.querySelector('.my-schliessen');
  function baueOptionen() {
    var alt = (document.querySelector('.my-optionen input:checked') || {}).value;
    optionen.textContent = '';
    for (var n = 1; n <= 4; n++) {
      var t = (document.getElementById('ue' + n).value || '').trim() || ('Gruppe ' + n);
      var l = document.createElement('label'); l.className = 'my-opt';
      var r = document.createElement('input'); r.type = 'radio'; r.name = 'urteil'; r.value = n;
      if (String(n) === alt) r.checked = true;
      var s = document.createElement('span'); s.textContent = t;
      l.appendChild(r); l.appendChild(s); optionen.appendChild(l);
    }
    knopf.disabled = !optionen.querySelector('input:checked');
  }
  for (var q = 1; q <= 4; q++) document.getElementById('ue' + q).addEventListener('input', baueOptionen);
  optionen.addEventListener('change', function () { knopf.disabled = false; document.querySelector('.my-schliessen-hinweis').hidden = true; });
  baueOptionen();
  knopf.addEventListener('click', function () {
    var w = document.getElementById('wendung');
    w.hidden = false; w.scrollIntoView({ behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' });
    knopf.textContent = 'Fall abgeschlossen ✓'; knopf.disabled = true;
    melde('Fall abgeschlossen.');
  });
  // Anstoß für die Fragenentwicklung: erst Beobachtungsfragen, dann Satzanfänge. Nimmt die Leitfrage nicht vorweg.
  Array.prototype.forEach.call(document.querySelectorAll('.my-anstoss'), function (b) {
    b.addEventListener('click', function () {
      var ziel = document.getElementById(b.getAttribute('aria-controls'));
      ziel.hidden = false; b.setAttribute('aria-expanded', 'true');
    });
  });
  Array.prototype.forEach.call(document.querySelectorAll('.my-anfang'), function (b) {
    b.addEventListener('click', function () {
      var f = document.getElementById('frage');
      f.value = b.textContent.replace(/…\?$/, '… ').replace(/…$/, '… ').replace(/\?$/, '');
      f.focus(); f.setSelectionRange(f.value.indexOf('…') + 0, f.value.indexOf('…') + 1);
    });
  });
  fortschritt();
}());

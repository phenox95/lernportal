/* Garden-Seiten: Offline-Speicher des Portals anmelden (sw.js im Portal-Stamm), wie bisher prefs.js auf den alten Seiten.
   Regel von sw.js: immer zuerst das Netz, der Speicher ist nur der Rückfall. ES5, sendet nichts. */
(function () {
  "use strict";
  var s = document.currentScript, stamm = (s && s.src || "").replace(/[^\/]*$/, "") + "../../";
  if (!stamm || !("serviceWorker" in navigator) || !window.isSecureContext) return;
  window.addEventListener("load", function () {
    navigator.serviceWorker.register(stamm + "sw.js", { scope: stamm })["catch"](function () { /* ohne Offline-Speicher weiter */ });
  });
})();

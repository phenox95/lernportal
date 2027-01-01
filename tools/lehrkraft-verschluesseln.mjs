#!/usr/bin/env node
// Verschlüsselt eine Begleitansicht (fertige, in sich geschlossene HTML-Datei) mit einem Passwort.
// Im Portal liegt nur die verschlüsselte Hülle. Ohne Passwort ist im Quelltext nichts lesbar.
//
// Aufruf (Passwort nie in eine Datei im Repo schreiben):
//   LP_PASSWORT='…' node tools/lehrkraft-verschluesseln.mjs quelle.html ziel/index.html
//
// Technik: PBKDF2-SHA-256 (600000 Runden) leitet den Schlüssel ab, AES-256-GCM verschlüsselt.
// Die Hülle fragt das Passwort im Browser ab, entschlüsselt dort (Web Crypto) und zeigt die Seite.
// Auf Wunsch merkt sich das Gerät das Passwort (localStorage), damit es am iPad nicht jedes Mal nötig ist.
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { webcrypto as c } from "node:crypto";
import { dirname, relative, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const [, , quelle, ziel] = process.argv;
const pw = process.env.LP_PASSWORT;
if (!quelle || !ziel || !pw) { console.error("Aufruf: LP_PASSWORT='…' node tools/lehrkraft-verschluesseln.mjs quelle.html ziel.html"); process.exit(1); }

const RUNDEN = 600000;
const b64 = (u) => Buffer.from(u).toString("base64");
const salt = c.getRandomValues(new Uint8Array(16));
const iv = c.getRandomValues(new Uint8Array(12));
const roh = await c.subtle.importKey("raw", new TextEncoder().encode(pw), "PBKDF2", false, ["deriveKey"]);
const key = await c.subtle.deriveKey({ name: "PBKDF2", salt, iterations: RUNDEN, hash: "SHA-256" }, roh, { name: "AES-GCM", length: 256 }, false, ["encrypt"]);
const enc = await c.subtle.encrypt({ name: "AES-GCM", iv }, key, new TextEncoder().encode(readFileSync(quelle, "utf8")));
const daten = JSON.stringify({ s: b64(salt), i: b64(iv), r: RUNDEN, d: b64(new Uint8Array(enc)) });

// Weg von der Zieldatei zur Wurzel des Repositorys: Die Hülle und die entschlüsselte Seite laden dort Garden-CSS und Skript.
const wurzel = "../".repeat(relative(resolve(dirname(fileURLToPath(import.meta.url)), ".."), resolve(dirname(ziel))).split(/[\\/]/).filter(Boolean).length);

const huelle = `<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow,noarchive">
<title>Lehrkraft</title>
<link rel="icon" href="${wurzel}assets/favicon/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="${wurzel}assets/garden/garden.css">
<link rel="stylesheet" href="${wurzel}assets/garden/begleit.css">
<script src="${wurzel}assets/garden/begleit.js"></script>
</head>
<body class="lb lb-tor">
<main>
<form id="fm">
<p class="lb-meta">Lernportal</p>
<h1>Lehrkraft</h1>
<p>Dieser Bereich ist verschlüsselt. Bitte Passwort eingeben.</p>
<label for="pw">Passwort</label>
<input id="pw" type="password" autocomplete="current-password" required>
<label class="merk"><input id="mk" type="checkbox"> Auf diesem Gerät merken</label>
<button type="submit">Öffnen</button>
<p id="f" role="alert"></p>
<p><a href="${wurzel}">Zum Portal</a></p>
</form>
</main>
<script type="application/json" id="daten">${daten}</script>
<script>
(function(){
var D=JSON.parse(document.getElementById("daten").textContent),K="lp-lehrkraft-pw";
function u8(b){var s=atob(b),a=new Uint8Array(s.length);for(var i=0;i<s.length;i++)a[i]=s.charCodeAt(i);return a}
async function auf(pw){
  var roh=await crypto.subtle.importKey("raw",new TextEncoder().encode(pw),"PBKDF2",false,["deriveKey"]);
  var key=await crypto.subtle.deriveKey({name:"PBKDF2",salt:u8(D.s),iterations:D.r,hash:"SHA-256"},roh,{name:"AES-GCM",length:256},false,["decrypt"]);
  var t=await crypto.subtle.decrypt({name:"AES-GCM",iv:u8(D.i)},key,u8(D.d));
  return new TextDecoder().decode(t);
}
async function los(pw,merken){
  var f=document.getElementById("f");f.textContent="Wird geöffnet …";
  if(!(window.crypto&&crypto.subtle)){f.textContent="Dieser Browser kann nicht entschlüsseln. Bitte die Seite über https öffnen.";return}
  try{var h=await auf(pw)}catch(e){f.textContent="Das Passwort stimmt nicht.";try{localStorage.removeItem(K)}catch(x){}return}
  if(merken){try{localStorage.setItem(K,pw)}catch(x){}}
  document.open();document.write(h);document.close();
}
document.getElementById("fm").addEventListener("submit",function(e){e.preventDefault();los(document.getElementById("pw").value,document.getElementById("mk").checked)});
try{var g=localStorage.getItem(K);if(g)los(g,false)}catch(e){}
})();
</script>
</body>
</html>
`;
mkdirSync(dirname(ziel), { recursive: true });
writeFileSync(ziel, huelle);
console.log("geschrieben:", ziel, Math.round(huelle.length / 1024) + " KB");

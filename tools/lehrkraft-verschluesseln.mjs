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
import { dirname } from "node:path";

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

const huelle = `<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow,noarchive">
<title>Lehrkraft</title>
<style>
:root{--bg:#f6f5f1;--c:#fff;--ink:#1b1b1b;--m:#555;--line:#d6d3ca;--g:#1f6b4a;--bad:#9b2c1d}
@media(prefers-color-scheme:dark){:root{--bg:#16181a;--c:#202325;--ink:#eee;--m:#aaa;--line:#3a3d40;--g:#6fcf9f;--bad:#f08a7a}}
*{box-sizing:border-box}body{margin:0;min-height:100vh;display:grid;place-items:center;background:var(--bg);color:var(--ink);font:18px/1.45 system-ui,sans-serif;padding:16px}
form{background:var(--c);border:2px solid var(--line);border-radius:14px;padding:20px;max-width:380px;width:100%}
h1{font-size:22px;margin:0 0 6px}p{color:var(--m);margin:0 0 14px}label{display:block;margin:0 0 6px}
input[type=password]{font:inherit;width:100%;padding:12px;border:2px solid var(--line);border-radius:10px;background:var(--bg);color:var(--ink)}
.merk{display:flex;gap:8px;align-items:center;margin:12px 0;color:var(--m)}.merk input{width:22px;height:22px}
button{font:inherit;width:100%;padding:12px;border:2px solid var(--g);border-radius:10px;background:var(--g);color:var(--c);min-height:48px}
#f{color:var(--bad);min-height:1.5em;margin:10px 0 0}
</style>
</head>
<body>
<form id="fm">
<h1>Lehrkraft</h1>
<p>Dieser Bereich ist verschlüsselt. Bitte Passwort eingeben.</p>
<label for="pw">Passwort</label>
<input id="pw" type="password" autocomplete="current-password" required>
<label class="merk"><input id="mk" type="checkbox"> Auf diesem Gerät merken</label>
<button type="submit">Öffnen</button>
<p id="f" role="alert"></p>
</form>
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
  var f=document.getElementById("f");f.textContent="";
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

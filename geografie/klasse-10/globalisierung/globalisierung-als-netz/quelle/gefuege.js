/* Wirkungsgefüge legen und schrittweise aufdecken. praesentation.py setzt diese Datei in die Seite ein. */
document.addEventListener("DOMContentLoaded", function () {
"use strict";
var $=function(s,r){return (r||document).querySelector(s)};
var $$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var NS="http://www.w3.org/2000/svg";
var layoutG;

/* ---------- Gefüge-Legefläche ---------- */
var CARDS=["Container","Kostensenkung","Welthandel","Handelsströme","Triade","multinationaler Konzern","Produktionsstandorte (Nike)","Lohnkosten","Dienstleistungsexport","Bangalore","Global City","Konzernzentrale"];
var VERBS=["ermöglicht","senkt","steuert","verlagert","verbindet","führt zu","dominiert","fördert","lenkt","zieht an"];
var canvas=$("#gcanvas"),lines=$("#glines"),svg=$("#gsvg");
var pos={},arrows=[],mode="move",pending=null,zentrum=null,els={},labelEls=[],menuEl=null;
function schmal(){return canvas.clientWidth>0&&canvas.clientWidth<600}
var angefasst=false,warSchmal=false;
function initPos(){pos={};angefasst=false;warSchmal=schmal();CARDS.forEach(function(c,i){pos[c]=warSchmal?{x:((i%3)+0.5)/3,y:0.56+Math.floor(i/3)*0.125}:{x:((i%6)+0.5)/6,y:i<6?0.66:0.86}})}
/* Die Bühne wird skaliert: Zeigerpositionen auf Layoutmaße umrechnen. */
function maß(){var r=canvas.getBoundingClientRect(),W=canvas.clientWidth,H=canvas.clientHeight;return {r:r,W:W,H:H,k:W?r.width/W:1}}
CARDS.forEach(function(c){
  var d=document.createElement("div");d.className="gcard";d.textContent=c.replace("Produktionsstandorte","Produktions­standorte").replace("Dienstleistungsexport","Dienstleistungs­export");
  d.tabIndex=0;d.setAttribute("role","button");d.dataset.c=c;canvas.appendChild(d);els[c]=d;attachDrag(d,c);
});
initPos();
function attachDrag(d,c){
  var sx,sy,ox,oy,moved=false,active=false;
  d.addEventListener("pointerdown",function(e){
    closeMenu();active=true;moved=false;d.setPointerCapture(e.pointerId);d.classList.add("drag");
    var m=maß();sx=e.clientX;sy=e.clientY;
    ox=(e.clientX-m.r.left)/m.k-pos[c].x*m.W;oy=(e.clientY-m.r.top)/m.k-pos[c].y*m.H;e.preventDefault();
  });
  d.addEventListener("pointermove",function(e){
    if(!active)return;if(Math.abs(e.clientX-sx)+Math.abs(e.clientY-sy)>6)moved=true;
    if(!moved)return;angefasst=true;var m=maß();
    var hw=d.offsetWidth/2/m.W,hh=d.offsetHeight/2/m.H;
    pos[c].x=Math.min(1-hw,Math.max(hw,((e.clientX-m.r.left)/m.k-ox)/m.W));
    pos[c].y=Math.min(1-hh,Math.max(hh,((e.clientY-m.r.top)/m.k-oy)/m.H));
    layoutG();
  });
  function end(e){if(!active)return;active=false;d.classList.remove("drag");try{d.releasePointerCapture(e.pointerId)}catch(x){}if(!moved)tap(c)}
  d.addEventListener("pointerup",end);d.addEventListener("pointercancel",function(){active=false;d.classList.remove("drag")});
  d.addEventListener("keydown",function(e){if(e.key==="Enter"||e.key===" "){e.preventDefault();tap(c)}});
}
function tap(c){
  if(mode==="arrow"){
    if(!pending){pending=c;layoutG();return}
    if(pending===c){pending=null;layoutG();return}
    var a={a:pending,b:c,label:""};arrows.push(a);pending=null;layoutG();openMenu(a);
  }else if(mode==="center"){zentrum=(zentrum===c)?null:c;layoutG()}
}
layoutG=function(){
  var W=canvas.clientWidth,H=canvas.clientHeight;if(!W)return;
  if(!angefasst&&!arrows.length&&schmal()!==warSchmal)initPos();
  svg.setAttribute("viewBox","0 0 "+W+" "+H);
  CARDS.forEach(function(c){
    var e=els[c];e.style.left=(pos[c].x*W)+"px";e.style.top=(pos[c].y*H)+"px";
    e.classList.toggle("zentrum",zentrum===c);e.classList.toggle("pending",pending===c);
  });
  while(lines.firstChild)lines.removeChild(lines.firstChild);
  labelEls.forEach(function(l){l.remove()});labelEls=[];
  arrows.forEach(function(a){
    var A={x:pos[a.a].x*W,y:pos[a.a].y*H},B={x:pos[a.b].x*W,y:pos[a.b].y*H};
    var dx=B.x-A.x,dy=B.y-A.y;if(Math.abs(dx)+Math.abs(dy)<2)return;
    function tc(el){var w=el.offsetWidth/2+6,h=el.offsetHeight/2+6;return Math.min(w/(Math.abs(dx)||1e-6),h/(Math.abs(dy)||1e-6))}
    var ta=tc(els[a.a]),tb=tc(els[a.b]);if(ta+tb>=1)return;
    var S={x:A.x+dx*ta,y:A.y+dy*ta},E={x:B.x-dx*tb,y:B.y-dy*tb};
    var ln=document.createElementNS(NS,"line");ln.setAttribute("x1",S.x);ln.setAttribute("y1",S.y);ln.setAttribute("x2",E.x);ln.setAttribute("y2",E.y);
    ln.setAttribute("stroke","currentColor");ln.setAttribute("stroke-width","3");ln.setAttribute("marker-end","url(#ah)");lines.appendChild(ln);
    var lb=document.createElement("button");lb.type="button";lb.className="alabel"+(a.label?"":" empty");lb.textContent=a.label||"Verb?";
    lb.style.left=((S.x+E.x)/2)+"px";lb.style.top=((S.y+E.y)/2)+"px";
    lb.addEventListener("click",function(ev){ev.stopPropagation();openMenu(a)});
    canvas.appendChild(lb);labelEls.push(lb);
  });
};
function closeMenu(){if(menuEl){menuEl.remove();menuEl=null}}
function openMenu(a){
  closeMenu();
  var W=canvas.clientWidth,H=canvas.clientHeight;
  var mx=(pos[a.a].x+pos[a.b].x)/2*W,my=(pos[a.a].y+pos[a.b].y)/2*H;
  var m=document.createElement("div");m.className="menu";
  VERBS.forEach(function(v){var b=document.createElement("button");b.type="button";b.textContent=v;b.addEventListener("click",function(){a.label=v;closeMenu();layoutG()});m.appendChild(b)});
  var del=document.createElement("button");del.type="button";del.className="del";del.textContent="Pfeil löschen";
  del.addEventListener("click",function(){arrows=arrows.filter(function(x){return x!==a});closeMenu();layoutG()});
  m.appendChild(del);canvas.appendChild(m);menuEl=m;
  var w=m.offsetWidth,h=m.offsetHeight;
  m.style.left=Math.max(6,Math.min(W-w-6,mx-w/2))+"px";m.style.top=Math.max(6,Math.min(H-h-6,my-h/2))+"px";
}
canvas.addEventListener("pointerdown",function(e){if(menuEl&&!menuEl.contains(e.target)&&!e.target.classList.contains("alabel"))closeMenu()});
function setMode(m){
  mode=m;pending=null;
  [["move","#m-move"],["arrow","#m-arrow"],["center","#m-center"]].forEach(function(p){$(p[1]).setAttribute("aria-pressed",String(p[0]===m))});
  $("#ghint").textContent={move:"Verschieben: Karten mit dem Finger oder der Maus ziehen.",arrow:"Pfeil ziehen: erst die Startkarte, dann die Zielkarte antippen, danach ein Verb wählen.",center:"Zentrum wählen: Karte antippen, die im Zentrum steht. Noch einmal antippen hebt es auf."}[m];
  layoutG();
}
$("#m-move").addEventListener("click",function(){setMode("move")});
$("#m-arrow").addEventListener("click",function(){setMode("arrow")});
$("#m-center").addEventListener("click",function(){setMode("center")});
$("#g-reset").addEventListener("click",function(){initPos();arrows=[];zentrum=null;pending=null;closeMenu();layoutG()});
$("#g-hint").addEventListener("click",function(){
  [["Container","Kostensenkung"],["Kostensenkung","Welthandel"]].forEach(function(p){
    if(!arrows.some(function(a){return a.a===p[0]&&a.b===p[1]}))arrows.push({a:p[0],b:p[1],label:""});
  });
  if(schmal()){pos["Container"]={x:0.17,y:0.08};pos["Kostensenkung"]={x:0.8,y:0.08};pos["Welthandel"]={x:0.8,y:0.36}}
  else{pos["Container"]={x:0.14,y:0.16};pos["Kostensenkung"]={x:0.42,y:0.16};pos["Welthandel"]={x:0.7,y:0.16}}
  layoutG();
});

/* ---------- Mögliches Ergebnis (aufdeckbar) ---------- */
(function(){
  var NW=170,NH=56,X0=6,Y0=8,DX=258,DY=112;
  var nodes=[["Container",0,0],["Kostensenkung",1,0],["Welthandel",2,0],["Handelsströme",3,0],["Konzernzentrale",0,1],["multinationaler|Konzern",1,1],["Produktions-|standorte",2,1],["Triade",3,1],["Global City",0,2],["Lohnkosten",2,2],["Bangalore",1,3],["Dienstleistungs-|export",2,3]];
  /* h: Zeile, von Spalte, bis Spalte. v: Spalte, von Zeile, bis Zeile. */
  var A=[["h",0,0,1,"senkt"],["h",0,1,2,"fördert"],["h",0,2,3,"erzeugt"],["v",3,1,0,"dominiert"],["h",1,0,1,"leitet"],["h",1,1,2,"verlagert"],["v",2,1,0,"steigert"],["v",0,2,1,"beherbergt"],["v",2,2,1,"lenkt Wahl"],["v",2,2,3,"zieht an"],["h",3,1,2,"betreibt"]];
  var nx=function(c){return X0+c*DX},ny=function(r){return Y0+r*DY};
  var VW=X0+3*DX+NW+6,VH=Y0+3*DY+NH+8;
  var s='<svg viewBox="0 0 '+VW+' '+VH+'" role="img" aria-label="Mögliches Wirkungsgefüge der Globalisierung"><defs><marker id="rah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--g)"/></marker></defs>';
  A.forEach(function(a,i){
    var x1,y1,x2,y2,lx,ly,anchor="middle";
    if(a[0]==="h"){var y=ny(a[1])+NH/2;x1=nx(a[2])+NW+4;x2=nx(a[3])-4;y1=y2=y;lx=(x1+x2)/2;ly=y-12}
    else{var x=nx(a[1])+NW/2,up=a[3]<a[2];x1=x2=x;y1=up?ny(a[2])-4:ny(a[2])+NH+4;y2=up?ny(a[3])+NH+4:ny(a[3])-4;lx=x+12;ly=(y1+y2)/2+6;anchor="start"}
    s+='<line class="rarrow" data-i="'+i+'" x1="'+x1+'" y1="'+y1+'" x2="'+x2+'" y2="'+y2+'" marker-end="url(#rah)"/>';
    s+='<text class="rlabel" data-i="'+i+'" x="'+lx+'" y="'+ly+'" text-anchor="'+anchor+'">'+a[4]+'</text>';
  });
  nodes.forEach(function(n){
    var parts=n[0].split("|"),cx=nx(n[1])+NW/2,cy=ny(n[2])+NH/2;
    s+='<g class="rnode'+(n[0]==="Welthandel"?" hot":"")+'"><rect x="'+nx(n[1])+'" y="'+ny(n[2])+'" width="'+NW+'" height="'+NH+'" rx="12"/>';
    if(parts.length===1)s+='<text x="'+cx+'" y="'+(cy+6)+'">'+parts[0]+'</text>';
    else s+='<text x="'+cx+'" y="'+(cy-4)+'">'+parts[0]+'</text><text x="'+cx+'" y="'+(cy+17)+'">'+parts[1]+'</text>';
    s+='</g>';
  });
  s+='</svg>';
  $("#refwrap").innerHTML=s;
  var k=0,total=A.length;
  function paint(){$$(".rarrow,.rlabel",$("#refwrap")).forEach(function(e){e.classList.toggle("on",parseInt(e.getAttribute("data-i"),10)<k)});$("#r-count").textContent=k+" von "+total}
  $("#r-next").addEventListener("click",function(){if(k<total){k++;paint()}});
  $("#r-all").addEventListener("click",function(){k=total;paint()});
  $("#r-reset").addEventListener("click",function(){k=0;paint()});
  paint();
})();

/* ---------- M2 markieren ---------- */
(function(){
  var all=$$(".gn-wort");
  all.forEach(function(t){t.addEventListener("click",function(){
    var an=t.getAttribute("aria-pressed")!=="true";t.setAttribute("aria-pressed",String(an));
    $("#m2count").textContent=all.filter(function(x){return x.getAttribute("aria-pressed")==="true"}).length+" von "+all.length+" markiert";
  })});
})();
if(window.ResizeObserver){new ResizeObserver(function(){layoutG()}).observe(canvas)}
window.addEventListener("resize",function(){layoutG()});
document.addEventListener("click",function(e){if(e.target.closest&&e.target.closest("#pr-vor,#pr-zur"))setTimeout(layoutG,60)});
if(document.fonts&&document.fonts.ready)document.fonts.ready.then(function(){layoutG()});
layoutG();
});

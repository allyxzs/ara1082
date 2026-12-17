"""Trilingual page for ARA 1082 (EN default, PT, ES)."""

PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1082 — Building Atlas</title>
<style>
*{box-sizing:border-box}
body{margin:0;font-family:system-ui,sans-serif;color:#eaf3ff;
background:radial-gradient(900px 520px at 8% -12%,#123a6e,transparent),
radial-gradient(820px 520px at 112% 112%,#0b2a52,transparent),#050d1a}
.wrap{max-width:1220px;margin:auto;padding:22px}
header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.07);
border:1px solid rgba(255,255,255,.15);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 15px;background:transparent;
color:#cfe5ff;font-weight:700;cursor:pointer;font-size:14px}
.pill button.on{background:linear-gradient(90deg,#4da3ff,#7cc4ff);color:#04182e}
.brand{padding:8px 12px;font-weight:800;letter-spacing:.04em}
h1{font-size:clamp(30px,5vw,54px);margin:20px 0 4px;line-height:1.05}
.sub{color:#a9c8ee;max-width:760px;line-height:1.55}
.filters{display:flex;flex-wrap:wrap;gap:12px 22px;align-items:center;margin:18px 0 4px}
.filters .lab{font-size:12px;text-transform:uppercase;letter-spacing:.09em;color:#7fa8d9;font-weight:800}
.grid{display:grid;grid-template-columns:1.45fr 1fr;gap:18px;margin-top:18px}
@media(max-width:900px){.grid{grid-template-columns:1fr}}
.card{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.13);
border-radius:26px;padding:22px;backdrop-filter:blur(14px)}
.card h2{margin:0 0 6px;font-size:20px}
.note{color:#93b8e4;font-size:14px;line-height:1.55}
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:14px;margin-top:14px}
.tile{background:linear-gradient(180deg,rgba(77,163,255,.14),rgba(255,255,255,.04));
border:1px solid rgba(125,190,255,.28);border-radius:20px;padding:14px;min-width:0}
.tile h3{margin:0;font-size:16px;overflow-wrap:anywhere}
.tile .meta{color:#a9c8ee;font-size:12.5px;margin:3px 0 10px}
.skyline{display:flex;align-items:flex-end;gap:7px;height:148px;
border-bottom:3px solid rgba(125,190,255,.45);padding:0 2px}
.bld{flex:1 1 0;min-width:16px;border-radius:6px 6px 0 0;cursor:pointer;position:relative;
border:1px solid rgba(255,255,255,.35);border-bottom:0;transition:opacity .2s,transform .2s;
background-image:repeating-linear-gradient(0deg,rgba(255,255,255,.28) 0 3px,transparent 3px 11px),
repeating-linear-gradient(90deg,rgba(255,255,255,.20) 0 3px,transparent 3px 10px)}
.bld:hover{transform:translateY(-3px)}
.bld.dim{opacity:.14}
.bld.sel{outline:3px solid #fff;outline-offset:2px}
.legend{display:flex;flex-wrap:wrap;gap:8px 16px;margin-top:14px;font-size:13px;color:#cfe5ff}
.legend i{display:inline-block;width:13px;height:13px;border-radius:4px;margin-right:6px;vertical-align:-2px}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(128px,1fr));gap:12px}
.kpi{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);
border-radius:20px;padding:15px}
.kpi b{font-size:30px;display:block;color:#fff}
.kpi span{color:#a9c8ee;font-size:11.5px;text-transform:uppercase;letter-spacing:.08em}
.hl{display:flex;flex-wrap:wrap;gap:6px 12px;justify-content:space-between;align-items:baseline;
padding:12px 15px;border-radius:15px;background:rgba(77,163,255,.10);
border:1px solid rgba(125,190,255,.25);margin-top:10px}
.hl span{color:#7fa8d9;font-size:12px;text-transform:uppercase;letter-spacing:.08em;font-weight:800}
.detail{margin-top:14px;padding:15px;border-radius:16px;background:rgba(255,255,255,.06);
border:1px dashed rgba(125,190,255,.45);line-height:1.6;overflow-wrap:anywhere}
.bar-row{display:grid;grid-template-columns:minmax(96px,150px) 1fr 34px;gap:10px;
align-items:center;margin-top:10px;font-size:14px}
.bar{height:14px;border-radius:999px;background:rgba(255,255,255,.10);overflow:hidden}
.bar i{display:block;height:100%;border-radius:999px;background:linear-gradient(90deg,#2f7fe0,#7cc4ff)}
textarea{width:100%;min-height:118px;border-radius:16px;border:1px solid rgba(255,255,255,.2);
background:#04101f;color:#eaf3ff;padding:14px;font-family:monospace;font-size:13px}
.btn{border:0;border-radius:999px;padding:12px 24px;font-weight:800;font-size:15px;
background:linear-gradient(90deg,#4da3ff,#7cc4ff);color:#04182e;cursor:pointer;margin-top:12px}
</style></head><body><div class="wrap">
<header><div class="pill"><span class="brand">ARA 1082</span></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="filters">
<span class="lab" data-i18n="filterUse"></span><div class="pill" id="use-filters"></div>
<span class="lab" data-i18n="filterCondition"></span><div class="pill" id="cond-filters"></div>
<span class="note" id="showing"></span>
</div>
<div class="grid">
<section class="card"><h2 data-i18n="map"></h2><p class="note" data-i18n="maphint"></p>
<div class="tiles" id="tiles"></div><div class="legend" id="legend"></div></section>
<section class="card"><h2 data-i18n="indicators"></h2>
<div class="kpis">
<div class="kpi"><span data-i18n="buildings"></span><b id="k-count">–</b></div>
<div class="kpi"><span data-i18n="neighborhoods"></span><b id="k-hoods">–</b></div>
<div class="kpi"><span data-i18n="meanAge"></span><b id="k-age">–</b></div>
<div class="kpi"><span data-i18n="meanCondition"></span><b id="k-cond">–</b></div>
</div>
<h2 style="margin-top:22px" data-i18n="highlights"></h2>
<div class="hl"><span data-i18n="oldest"></span><strong id="hl-oldest">–</strong></div>
<div class="hl"><span data-i18n="worst"></span><strong id="hl-worst">–</strong></div>
<div class="hl"><span data-i18n="tallest"></span><strong id="hl-tallest">–</strong></div>
<div class="detail" id="detail"></div>
</section>
</div>
<div class="grid">
<section class="card"><h2 data-i18n="byUse"></h2><div id="by-use"></div></section>
<section class="card"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="analyze"></button>
<p id="msg" class="note"></p></section>
</div>
<p class="note" data-i18n="limits"></p>
</div>
<script>
const I18N={
en:{title:"Building Atlas",subtitle:"A dark city atlas of your buildings by neighborhood — age, use and condition at a glance, private and offline on your machine.",map:"Neighborhood map",maphint:"Each tile is a neighborhood: building height shows floors, color shows condition (1–5). Click a building for its record.",filterUse:"Use",filterCondition:"Condition",all:"All",indicators:"City indicators",buildings:"Buildings",neighborhoods:"Neighborhoods",meanAge:"Mean age (yrs)",meanCondition:"Mean condition",highlights:"Highlights",oldest:"Oldest",worst:"Worst condition",tallest:"Tallest",byUse:"Buildings by use",years:"yrs",floors:"floors",condition:"condition",built:"built",age:"age",showing:"showing",try:"Map your buildings",tryhint:'Paste JSON like the example ({"buildings":[...]}) with name, neighborhood, year, use, condition 1–5 and floors, then analyze locally.',analyze:"Analyze",limits:"Honest limits: a local atlas of buildings you provide; the demo uses fictional buildings and neighborhoods. It is not an official registry and does not replace municipal records, inspections or engineering assessments.",residential:"Residential",commercial:"Commercial",office:"Office",cultural:"Cultural",industrial:"Industrial",public:"Public",c1:"1 · critical",c2:"2 · poor",c3:"3 · fair",c4:"4 · good",c5:"5 · excellent",ok:"Atlas updated.",err:"Invalid JSON or buildings."},
pt:{title:"Atlas de Prédios",subtitle:"Atlas urbano escuro dos seus prédios por bairro — idade, uso e estado num olhar, privado e offline na sua máquina.",map:"Mapa por bairro",maphint:"Cada bloco é um bairro: a altura do prédio mostra os andares e a cor mostra o estado (1–5). Clique num prédio para ver a ficha.",filterUse:"Uso",filterCondition:"Estado",all:"Todos",indicators:"Indicadores da cidade",buildings:"Prédios",neighborhoods:"Bairros",meanAge:"Idade média (anos)",meanCondition:"Estado médio",highlights:"Destaques",oldest:"Mais antigo",worst:"Pior estado",tallest:"Mais alto",byUse:"Prédios por uso",years:"anos",floors:"andares",condition:"estado",built:"construído em",age:"idade",showing:"mostrando",try:"Mapeie seus prédios",tryhint:'Cole JSON como o exemplo ({"buildings":[...]}) com name, neighborhood, year, use, condition 1–5 e floors, e analise localmente.',analyze:"Analisar",limits:"Limites honestos: atlas local dos prédios que você fornece; a demo usa prédios e bairros fictícios. Não é cadastro oficial e não substitui registros municipais, vistorias nem avaliações de engenharia.",residential:"Residencial",commercial:"Comercial",office:"Escritórios",cultural:"Cultural",industrial:"Industrial",public:"Público",c1:"1 · crítico",c2:"2 · ruim",c3:"3 · regular",c4:"4 · bom",c5:"5 · excelente",ok:"Atlas atualizado.",err:"JSON ou prédios inválidos."},
es:{title:"Atlas de Edificios",subtitle:"Atlas urbano oscuro de tus edificios por barrio — edad, uso y estado de un vistazo, privado y sin conexión en tu máquina.",map:"Mapa por barrio",maphint:"Cada bloque es un barrio: la altura del edificio muestra las plantas y el color muestra el estado (1–5). Haz clic en un edificio para ver su ficha.",filterUse:"Uso",filterCondition:"Estado",all:"Todos",indicators:"Indicadores de la ciudad",buildings:"Edificios",neighborhoods:"Barrios",meanAge:"Edad media (años)",meanCondition:"Estado medio",highlights:"Destacados",oldest:"Más antiguo",worst:"Peor estado",tallest:"Más alto",byUse:"Edificios por uso",years:"años",floors:"plantas",condition:"estado",built:"construido en",age:"edad",showing:"mostrando",try:"Mapea tus edificios",tryhint:'Pega JSON como el ejemplo ({"buildings":[...]}) con name, neighborhood, year, use, condition 1–5 y floors, y analiza localmente.',analyze:"Analizar",limits:"Límites honestos: atlas local de los edificios que aportas; la demo usa edificios y barrios ficticios. No es un registro oficial y no sustituye los registros municipales, las inspecciones ni las evaluaciones de ingeniería.",residential:"Residencial",commercial:"Comercial",office:"Oficinas",cultural:"Cultural",industrial:"Industrial",public:"Público",c1:"1 · crítico",c2:"2 · malo",c3:"3 · regular",c4:"4 · bueno",c5:"5 · excelente",ok:"Atlas actualizado.",err:"JSON o edificios no válidos."}};
const USES=["residential","commercial","office","cultural","industrial","public"];
const COLORS={1:"#ff5a5a",2:"#ff9f43",3:"#ffd166",4:"#38d9a9",5:"#4da3ff"};
let lang=localStorage.getItem("ara1082-lang")||"en"; if(!I18N[lang])lang="en";
let data=null,sel=null,useFilter="",condFilter=0;
const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const matches=b=>(!useFilter||b.use===useFilter)&&(!condFilter||b.condition===condFilter);
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function render(){const d=data,t=I18N[lang];
 document.getElementById("k-count").textContent=d.count;
 document.getElementById("k-hoods").textContent=d.neighborhoods;
 document.getElementById("k-age").textContent=d.mean_age;
 document.getElementById("k-cond").textContent=d.mean_condition+"/5";
 document.getElementById("hl-oldest").textContent=d.oldest.name+" · "+d.oldest.year+" ("+d.oldest.age+" "+t.years+")";
 document.getElementById("hl-worst").textContent=d.worst_condition.name+" · "+d.worst_condition.condition+"/5";
 document.getElementById("hl-tallest").textContent=d.tallest.name+" · "+d.tallest.floors+" "+t.floors;
 document.getElementById("use-filters").innerHTML=
  '<button data-use="" class="'+(useFilter?"":"on")+'">'+t.all+"</button>"+
  USES.map(u=>'<button data-use="'+u+'" class="'+(useFilter===u?"on":"")+'">'+t[u]+"</button>").join("");
 document.getElementById("cond-filters").innerHTML=
  '<button data-cond="0" class="'+(condFilter?"":"on")+'">'+t.all+"</button>"+
  [1,2,3,4,5].map(c=>'<button data-cond="'+c+'" class="'+(condFilter===c?"on":"")+'">'+c+"</button>").join("");
 document.querySelectorAll("[data-use]").forEach(b=>b.onclick=()=>{useFilter=b.dataset.use;render();});
 document.querySelectorAll("[data-cond]").forEach(b=>b.onclick=()=>{condFilter=+b.dataset.cond;render();});
 const shown=d.buildings.filter(matches).length;
 document.getElementById("showing").textContent=t.showing+" "+shown+"/"+d.count;
 document.getElementById("tiles").innerHTML=d.by_neighborhood.map(g=>{
  const bs=d.buildings.filter(b=>b.neighborhood===g.neighborhood);
  return '<div class="tile"><h3>'+esc(g.neighborhood)+'</h3><p class="meta">'+g.count+" "+t.buildings.toLowerCase()+" · "+t.meanAge.toLowerCase()+" "+g.mean_age+" · "+t.condition+" "+g.mean_condition+'/5</p><div class="skyline">'+
   bs.map(b=>{const h=Math.min(140,26+b.floors*3.6);
    return '<div class="bld'+(matches(b)?"":" dim")+(sel===b.name?" sel":"")+'" data-name="'+esc(b.name)+
     '" title="'+esc(b.name)+" · "+b.year+'" style="height:'+h+"px;background-color:"+COLORS[b.condition]+'"></div>';}).join("")+
   "</div></div>";}).join("");
 document.querySelectorAll("[data-name]").forEach(e=>e.onclick=()=>{sel=e.dataset.name;render();});
 document.getElementById("legend").innerHTML=[1,2,3,4,5].map(c=>
  "<span><i style='background:"+COLORS[c]+"'></i>"+t["c"+c]+"</span>").join("");
 const maxUse=Math.max(...USES.map(u=>d.by_use[u]||0),1);
 document.getElementById("by-use").innerHTML=USES.filter(u=>d.by_use[u]).map(u=>
  '<div class="bar-row"><span>'+t[u]+'</span><div class="bar"><i style="width:'+
  (d.by_use[u]/maxUse*100)+'%"></i></div><strong>'+d.by_use[u]+"</strong></div>").join("");
 const b=d.buildings.find(x=>x.name===sel)||d.buildings[0];
 document.getElementById("detail").innerHTML="<strong>"+esc(b.name)+"</strong> · "+esc(b.neighborhood)+
  "<br>"+t[b.use]+" · "+t.built+" "+b.year+" · "+t.age+" "+b.age+" "+t.years+
  "<br>"+b.floors+" "+t.floors+" · "+t.condition+" "+b.condition+"/5 ("+t["c"+b.condition]+")";}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{
 lang=b.dataset.lang;localStorage.setItem("ara1082-lang",lang);apply();});
document.getElementById("run").onclick=async()=>{try{
 const r=await fetch("/api/atlas",{method:"POST",headers:{"Content-Type":"application/json"},
  body:document.getElementById("input").value});
 if(!r.ok)throw 0; data=await r.json(); sel=null; render();
 document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
document.getElementById("input").value=JSON.stringify({buildings:[
 {name:"Edifício Aurora",neighborhood:"Centro",year:1962,use:"residential",condition:3,floors:14},
 {name:"Torre Central",neighborhood:"Centro",year:2008,use:"office",condition:5,floors:28}]},null,2);
apply();
</script></body></html>
"""

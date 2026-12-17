"""Trilingual page for ARA 1102 (EN default, PT, ES).

Night-notebook look: deep petrol-blue paper with ruled lines and a spiral
margin, a timeline of nights as mint bars, amber for nights below goal.
"""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1102 — Healthy Sleep Diary</title>
<style>
*{box-sizing:border-box}
body{margin:0;font-family:system-ui,sans-serif;color:#e6fff6;
background:radial-gradient(900px 520px at 8% -12%,#0b4a5a,transparent),radial-gradient(820px 520px at 112% 112%,#064e3b,transparent),#04222b}
.wrap{max-width:1180px;margin:auto;padding:22px}
header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;gap:6px;flex-wrap:wrap;background:rgba(255,255,255,.08);border:1px solid rgba(94,234,212,.28);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#ccfbf1;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#34d399,#5eead4);color:#04222b}
h1{font-size:clamp(30px,5vw,52px);margin:18px 0 4px}
.sub{color:#a9d8d2;max-width:760px;line-height:1.55}
.notebook{position:relative;margin-top:22px;border-radius:26px;padding:24px 24px 24px 64px;
background:repeating-linear-gradient(180deg,rgba(94,234,212,.07) 0 1px,transparent 1px 34px),rgba(6,48,61,.72);
border:1px solid rgba(94,234,212,.25);backdrop-filter:blur(14px)}
.notebook:before{content:"";position:absolute;left:38px;top:0;bottom:0;width:2px;background:rgba(251,191,36,.45)}
.spiral{position:absolute;left:14px;top:26px;bottom:26px;width:14px;
background:radial-gradient(circle at 7px 10px,#04222b 5px,rgba(94,234,212,.55) 6px,transparent 7px);background-size:14px 44px;background-repeat:repeat-y}
.timeline{display:flex;align-items:flex-end;gap:6px;min-height:210px;margin-top:14px;overflow-x:auto;padding-bottom:4px}
.night{flex:1 0 44px;display:flex;flex-direction:column;align-items:center;gap:6px;cursor:pointer;background:none;border:0;color:inherit;font:inherit;padding:0}
.bar{width:min(38px,80%);border-radius:9px 9px 3px 3px;background:linear-gradient(180deg,#5eead4,#059669);transition:height .5s}
.night.below .bar{background:linear-gradient(180deg,#fcd34d,#d97706)}
.night.sel .bar{outline:3px solid #e6fff6;outline-offset:2px}
.moon{color:#5eead4;font-size:15px;line-height:1}
.night.below .moon{color:#fbbf24}
.ndate{font-size:11px;color:#99d8cf}
.nhours{font-size:12px;font-weight:700}
.goal-line{border-top:2px dashed #5eead4;color:#5eead4;font-size:12px;padding-top:4px;margin-top:8px}
.grid{display:grid;grid-template-columns:1.2fr 1fr;gap:18px;margin-top:18px}
@media(max-width:880px){.grid{grid-template-columns:1fr}.notebook{padding-left:52px}}
.card{background:rgba(255,255,255,.07);border:1px solid rgba(94,234,212,.2);border-radius:26px;padding:22px;backdrop-filter:blur(14px)}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(138px,1fr));gap:14px}
.kpi{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:20px;padding:16px}
.kpi b{font-size:27px;display:block;color:#5eead4}
.kpi span{color:#a9d8d2;font-size:12px;text-transform:uppercase;letter-spacing:.08em}
.row{display:flex;flex-wrap:wrap;gap:8px;justify-content:space-between;padding:11px 14px;border-radius:15px;background:rgba(255,255,255,.06);margin-top:9px;cursor:pointer;border:1px solid transparent}
.row.sel{border-color:#34d399}
.row .q{color:#5eead4;letter-spacing:2px}
.chip{display:inline-block;margin:4px 6px 0 0;padding:7px 13px;border-radius:999px;background:rgba(52,211,153,.16);border:1px solid rgba(94,234,212,.4);font-size:14px}
.detail{margin-top:14px;padding:16px;border-radius:18px;background:rgba(4,34,43,.65);border:1px solid rgba(94,234,212,.3);line-height:1.6}
form.add{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:12px;margin-top:12px}
form.add label{font-size:12px;text-transform:uppercase;letter-spacing:.07em;color:#a9d8d2;display:block}
input,textarea{width:100%;margin-top:5px;border-radius:14px;border:1px solid rgba(94,234,212,.3);background:#031a21;color:#e6fff6;padding:11px;font:inherit}
textarea{min-height:118px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 22px;font-weight:800;background:linear-gradient(90deg,#34d399,#5eead4);color:#04222b;cursor:pointer;margin-top:14px}
.note{color:#93c9c0;font-size:14px;line-height:1.55;margin-top:16px}
.limits{border:1px solid rgba(251,191,36,.5);background:rgba(251,191,36,.09);border-radius:18px;padding:16px 18px;margin-top:18px;line-height:1.6;color:#fef3c7}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1102</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<section class="notebook"><div class="spiral"></div>
<h2 data-i18n="timeline"></h2>
<div class="timeline" id="timeline"></div>
<div class="goal-line" id="goalline"></div>
<p class="note" data-i18n="timelinehint"></p>
<div class="detail" id="detail"></div></section>
<div class="grid">
<section class="card"><h2 data-i18n="indicators"></h2><div class="kpis">
<div class="kpi"><span data-i18n="nights"></span><b id="k-count">–</b></div>
<div class="kpi"><span data-i18n="avgdur"></span><b id="k-avg">–</b></div>
<div class="kpi"><span data-i18n="regularity"></span><b id="k-reg">–</b></div>
<div class="kpi"><span data-i18n="trend"></span><b id="k-trend">–</b></div>
<div class="kpi"><span data-i18n="belowgoal"></span><b id="k-below">–</b></div>
<div class="kpi"><span data-i18n="quality"></span><b id="k-quality">–</b></div></div>
<h2 data-i18n="symptoms"></h2><div id="symptoms"></div>
<p class="note" id="bestworst"></p></section>
<section class="card"><h2 data-i18n="entries"></h2><div id="entries"></div></section>
</div>
<section class="card" style="margin-top:18px"><h2 data-i18n="addnight"></h2>
<form class="add" id="addform">
<div><label data-i18n="date"></label><input type="date" id="f-date" required></div>
<div><label data-i18n="bedtime"></label><input type="time" id="f-bed" value="23:00" required></div>
<div><label data-i18n="waketime"></label><input type="time" id="f-wake" value="07:00" required></div>
<div><label data-i18n="qualitylabel"></label><input type="number" id="f-quality" min="1" max="5" value="4" required></div>
<div><label data-i18n="symptomslabel"></label><input type="text" id="f-symptoms"></div>
</form>
<button class="btn" id="addbtn" data-i18n="add"></button>
<h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br>
<button class="btn" id="run" data-i18n="analyze"></button><p id="msg" class="note"></p></section>
<p class="limits" data-i18n="limits"></p></div>
<script>
const I18N={
en:{title:"Healthy Sleep Diary",subtitle:"A petrol-blue night notebook for your sleep: record each night — bedtime, wake time, quality, symptoms and notes — and watch duration, regularity and evolution over time. Private and offline.",timeline:"Timeline of nights",timelinehint:"Mint bars met your personal goal; amber bars fell below it. Click a night to open its notebook page.",goal:"personal goal",indicators:"Diary indicators",nights:"Nights",avgdur:"Average duration",regularity:"Regularity /100",trend:"Trend (min)",belowgoal:"Nights below goal",quality:"Avg quality /5",symptoms:"Symptom summary (personal records)",entries:"Notebook entries",addnight:"Record a new night",date:"Date",bedtime:"Bedtime",waketime:"Wake time",qualitylabel:"Quality 1–5",symptomslabel:"Symptoms (comma separated)",add:"Add night",try:"Analyze your diary JSON",tryhint:"Paste JSON like the example (entries plus optional goal_hours) and analyze locally.",analyze:"Analyze",limits:"Honest limits: this diary only organizes what you record. It does not diagnose sleep disorders and does not replace a health professional. Symptoms here are personal records, not a clinical assessment — if sleep problems persist, talk to a doctor.",ok:"Diary updated.",err:"Invalid JSON or entries.",up:"improving",down:"declining",stable:"stable",met:"goal met",below:"below goal",best:"Best night",worst:"Worst night",streak:"goal streak",hours:"h",nosymptoms:"No symptoms recorded.",detailnote:"Note"},
pt:{title:"Diário de Sono Saudável",subtitle:"Um caderno noturno azul-petróleo para o seu sono: registre cada noite — hora de dormir, hora de acordar, qualidade, sintomas e observações — e acompanhe duração, regularidade e evolução ao longo do tempo. Privado e offline.",timeline:"Linha do tempo de noites",timelinehint:"Barras menta atingiram sua meta pessoal; barras âmbar ficaram abaixo dela. Clique numa noite para abrir sua página do caderno.",goal:"meta pessoal",indicators:"Indicadores do diário",nights:"Noites",avgdur:"Duração média",regularity:"Regularidade /100",trend:"Tendência (min)",belowgoal:"Noites abaixo da meta",quality:"Qualidade média /5",symptoms:"Resumo de sintomas (registros pessoais)",entries:"Páginas do caderno",addnight:"Registrar uma nova noite",date:"Data",bedtime:"Hora de dormir",waketime:"Hora de acordar",qualitylabel:"Qualidade 1–5",symptomslabel:"Sintomas (separados por vírgula)",add:"Adicionar noite",try:"Analise o JSON do seu diário",tryhint:"Cole JSON como o exemplo (entries e goal_hours opcional) e analise localmente.",analyze:"Analisar",limits:"Limites honestos: este diário apenas organiza o que você registra. Ele não diagnostica distúrbios do sono e não substitui um profissional de saúde. Os sintomas aqui são registros pessoais, não uma avaliação clínica — se os problemas de sono persistirem, procure um médico.",ok:"Diário atualizado.",err:"JSON ou registros inválidos.",up:"melhorando",down:"piorando",stable:"estável",met:"meta atingida",below:"abaixo da meta",best:"Melhor noite",worst:"Pior noite",streak:"sequência na meta",hours:"h",nosymptoms:"Nenhum sintoma registrado.",detailnote:"Observação"},
es:{title:"Diario de Sueño Saludable",subtitle:"Un cuaderno nocturno azul petróleo para tu sueño: registra cada noche — hora de dormir, hora de despertar, calidad, síntomas y notas — y sigue la duración, la regularidad y la evolución con el tiempo. Privado y sin conexión.",timeline:"Línea de tiempo de noches",timelinehint:"Las barras menta alcanzaron tu meta personal; las barras ámbar quedaron por debajo. Haz clic en una noche para abrir su página del cuaderno.",goal:"meta personal",indicators:"Indicadores del diario",nights:"Noches",avgdur:"Duración media",regularity:"Regularidad /100",trend:"Tendencia (min)",belowgoal:"Noches bajo la meta",quality:"Calidad media /5",symptoms:"Resumen de síntomas (registros personales)",entries:"Páginas del cuaderno",addnight:"Registrar una noche nueva",date:"Fecha",bedtime:"Hora de dormir",waketime:"Hora de despertar",qualitylabel:"Calidad 1–5",symptomslabel:"Síntomas (separados por comas)",add:"Añadir noche",try:"Analiza el JSON de tu diario",tryhint:"Pega JSON como el ejemplo (entries y goal_hours opcional) y analiza localmente.",analyze:"Analizar",limits:"Límites honestos: este diario solo organiza lo que registras. No diagnostica trastornos del sueño y no sustituye a un profesional de la salud. Los síntomas aquí son registros personales, no una evaluación clínica: si los problemas de sueño persisten, consulta a un médico.",ok:"Diario actualizado.",err:"JSON o registros no válidos.",up:"mejorando",down:"empeorando",stable:"estable",met:"meta alcanzada",below:"bajo la meta",best:"Mejor noche",worst:"Peor noche",streak:"racha en la meta",hours:"h",nosymptoms:"Sin síntomas registrados.",detailnote:"Nota"}};
let lang=localStorage.getItem("ara1102-lang")||"en"; if(!I18N[lang])lang="en";
let data=null,sel=0;
function stars(q){return "★".repeat(q)+"☆".repeat(5-q);}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function render(){const d=data,t=I18N[lang];
 document.getElementById("k-count").textContent=d.count;
 document.getElementById("k-avg").textContent=d.avg_duration_h+" "+t.hours;
 document.getElementById("k-reg").textContent=d.regularity_score;
 document.getElementById("k-trend").textContent=(d.trend_min>0?"+":"")+d.trend_min+" · "+t[d.trend_direction];
 document.getElementById("k-below").textContent=d.below_goal_count+" / "+d.count;
 document.getElementById("k-quality").textContent=d.avg_quality;
 document.getElementById("goalline").textContent="┄ "+t.goal+": "+d.goal_hours+" "+t.hours+" · "+t.streak+": "+d.goal_streak;
 document.getElementById("timeline").innerHTML=d.nights.map((n,i)=>
  '<button class="night'+(n.below_goal?" below":"")+(i===sel?" sel":"")+'" data-i="'+i+'">'+
  '<span class="moon">☾</span><span class="nhours">'+n.duration_h+t.hours+'</span>'+
  '<span class="bar" style="height:'+Math.max(26,n.duration_min/600*150)+'px"></span>'+
  '<span class="ndate">'+n.date.slice(5)+'</span></button>').join("");
 document.getElementById("entries").innerHTML=d.nights.map((n,i)=>
  '<div class="row'+(i===sel?" sel":"")+'" data-i="'+i+'"><strong>'+n.date+'</strong>'+
  '<span>'+n.bedtime+" → "+n.wake+" · "+n.duration_h+t.hours+'</span>'+
  '<span class="q">'+stars(n.quality)+'</span></div>').join("");
 const n=d.nights[sel];
 document.getElementById("detail").innerHTML="<strong>"+n.date+"</strong> · "+n.bedtime+" → "+n.wake+
  " · "+n.duration_h+t.hours+" · "+stars(n.quality)+" · "+(n.below_goal?t.below:t.met)+
  (n.symptoms.length?"<br>"+n.symptoms.join(", "):"")+
  (n.notes?"<br>"+t.detailnote+": "+n.notes:"");
 document.getElementById("symptoms").innerHTML=d.symptoms.length?
  d.symptoms.map(s=>'<span class="chip">'+s.symptom+" ×"+s.nights+" ("+s.pct+"%)</span>").join(""):
  '<span class="chip">'+t.nosymptoms+"</span>";
 document.getElementById("bestworst").textContent=t.best+": "+d.best_night.date+" ("+stars(d.best_night.quality)+") · "+
  t.worst+": "+d.worst_night.date+" ("+stars(d.worst_night.quality)+")";
 document.querySelectorAll("[data-i]").forEach(e=>e.onclick=()=>{sel=+e.dataset.i;render();});}
async function post(payload){const r=await fetch("/api/diario",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(payload)});
 if(!r.ok)throw 0; data=await r.json(); sel=data.nights.length-1; render();
 document.getElementById("msg").textContent=I18N[lang].ok;}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1102-lang",lang);apply();});
document.getElementById("run").onclick=async()=>{try{await post(JSON.parse(document.getElementById("input").value));}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
document.getElementById("addbtn").onclick=async()=>{try{
 const entries=data.nights.map(n=>({date:n.date,bedtime:n.bedtime,wake:n.wake,quality:n.quality,symptoms:n.symptoms,notes:n.notes}));
 entries.push({date:document.getElementById("f-date").value,bedtime:document.getElementById("f-bed").value,
  wake:document.getElementById("f-wake").value,quality:+document.getElementById("f-quality").value,
  symptoms:document.getElementById("f-symptoms").value.split(",").map(s=>s.trim()).filter(Boolean),notes:""});
 await post({entries:entries,goal_hours:data.goal_hours});}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;sel=d.nights.length-1;apply();});
document.getElementById("input").value=JSON.stringify({goal_hours:8,entries:[{date:"2026-12-16",bedtime:"23:00",wake:"07:20",quality:5,symptoms:[],notes:"Best morning in weeks."}]},null,2);
apply();
</script></body></html>
"""

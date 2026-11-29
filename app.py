import streamlit as st
import streamlit.components.v1 as components

# Configuración de la pestaña del navegador
st.set_page_config(page_title="PancitaFeliz", page_icon="🐶", layout="wide")

# Quita el espacio vacío que Streamlit deja arriba y a los lados
st.markdown(
    "<style>.block-container{padding:0 !important;max-width:100% !important}"
    "header{visibility:hidden}</style>",
    unsafe_allow_html=True,
)

# Aquí va toda la página web (HTML + CSS + JavaScript) guardada como texto
PAGINA = r"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>PancitaFeliz</title>
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;800&display=swap" rel="stylesheet">
<style>
:root{--g:#2f8f5b;--gd:#1f6b42;--o:#f28c28;--bg:#fbf6ea;--card:#fff;--tx:#25332b;--mu:#66756c;--sh:0 8px 24px rgba(31,107,66,.12);--soft:#e8f4ec;
box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#141c17;--card:#1d2922;--tx:#eef3ef;--mu:#a3b3a9;--soft:#22342a;--sh:0 8px 24px rgba(0,0,0,.4)}}
:root[data-theme="dark"]{--bg:#141c17;--card:#1d2922;--tx:#eef3ef;--mu:#a3b3a9;--soft:#22342a;--sh:0 8px 24px rgba(0,0,0,.4)}
*{box-sizing:border-box}html{scroll-behavior:smooth;height:100%;scroll-padding-top:70px}
body{margin:0;font-family:Nunito,system-ui,sans-serif;background:var(--bg);color:var(--tx);line-height:1.6}
h1,h2,h3{line-height:1.2;margin:0 0 .5em}h2{font-size:clamp(1.6rem,4vw,2.3rem)}
section{padding:70px 20px}.w{max-width:1050px;margin:auto}
nav{position:sticky;top:0;z-index:20;background:var(--bg);display:flex;justify-content:space-between;align-items:center;padding:12px 20px;border-bottom:1px solid var(--soft)}
nav b{font-size:1.3rem;color:var(--g)}nav b span{color:var(--o)}
nav div{display:flex;gap:16px;overflow-x:auto}nav a{color:var(--tx);text-decoration:none;font-weight:600;font-size:.9rem;white-space:nowrap}nav a:hover{color:var(--g)}
.btn{display:inline-block;background:var(--o);color:#fff;border:0;padding:14px 26px;border-radius:50px;font:800 1rem Nunito,sans-serif;text-decoration:none;cursor:pointer;box-shadow:0 6px 16px rgba(242,140,40,.4);transition:transform .2s}
.btn:hover{transform:translateY(-3px)}
.hero{display:grid;grid-template-columns:1.1fr .9fr;gap:30px;align-items:center;min-height:80vh}
.hero h1{font-size:clamp(2rem,5vw,3.4rem);color:var(--gd)}.hero p{color:var(--mu);font-size:1.1rem}
.pic{background:var(--soft);border-radius:50% 40% 50% 40%;aspect-ratio:1;display:grid;place-items:center;font-size:clamp(4rem,12vw,7rem);position:relative;animation:fl 5s ease-in-out infinite}
.pic i{position:absolute;font-style:normal;font-size:.4em;background:var(--card);border-radius:50%;padding:10px;box-shadow:var(--sh)}
@keyframes fl{50%{transform:translateY(-12px)}}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:18px}
.card{background:var(--card);border-radius:22px;padding:24px;box-shadow:var(--sh)}
.ic{font-size:2rem}.alt{background:var(--soft)}.alt .card{background:var(--card)}
.step{text-align:center}.step em{display:grid;place-items:center;width:46px;height:46px;border-radius:50%;background:var(--g);color:#fff;font:800 1.2rem Nunito;margin:0 auto 10px}
.plan.pre{border:3px solid var(--o);transform:scale(1.03);position:relative}
.tag{position:absolute;top:-14px;right:20px;background:var(--o);color:#fff;padding:3px 14px;border-radius:20px;font-weight:800;font-size:.8rem}
.plan ul{padding-left:20px;color:var(--mu)}.big{font-size:1.6rem;font-weight:800;color:var(--g)}
.rv{opacity:0;transform:translateY(24px);transition:.7s}.rv.on{opacity:1;transform:none}
.kpi{text-align:center}.kpi b{display:block;font-size:2.3rem;color:var(--g)}.kpi span{color:var(--mu);font-size:.9rem}
.tabs{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 18px}
.tabs button{border:2px solid var(--g);background:none;color:var(--g);padding:8px 16px;border-radius:30px;font:700 .9rem Nunito;cursor:pointer}
.tabs button.on{background:var(--g);color:#fff}
.row{display:grid;grid-template-columns:minmax(110px,38%) 1fr 48px;gap:10px;align-items:center;margin:9px 0;font-size:.88rem}
.bar{background:var(--soft);border-radius:10px;height:18px;overflow:hidden}.bar i{display:block;height:100%;width:0;background:linear-gradient(90deg,var(--g),#5fc08a);border-radius:10px;transition:width 1s}
.note{color:var(--mu);font-size:.85rem;margin-top:12px}
.cta{text-align:center;background:var(--g);color:#fff;border-radius:30px;padding:50px 20px}
footer{text-align:center;color:var(--mu);padding:30px 20px;font-size:.9rem}
@media(max-width:760px){.hero{grid-template-columns:1fr;text-align:center}.pic{max-width:300px;margin:auto}nav b{display:none}.plan.pre{transform:none}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
</style>
</head>
<body>
<nav><b>Pancita<span>Feliz</span></b><div>
<a href="#problema">Problema</a><a href="#solucion">Solución</a><a href="#como">Cómo funciona</a><a href="#planes">Planes</a><a href="#beneficios">Beneficios</a><a href="#resultados">Resultados</a></div></nav>

<section><div class="w hero">
<div><h1>Pregunta con una foto, alimenta con tranquilidad</h1>
<p><b>PancitaFeliz</b> es una propuesta de aplicación móvil que usa inteligencia artificial para ayudar a tutores de perros y gatos a saber si un alimento es adecuado para su mascota.</p>
<a class="btn" href="#como">Descubre cómo funciona</a></div>
<div class="pic">🐶<i style="top:2%;left:6%">🐱</i><i style="bottom:6%;right:4%">🍎</i><i style="bottom:10%;left:0">📱</i></div>
</div></section>

<section id="problema" class="alt"><div class="w rv">
<h2>El problema</h2>
<div class="grid">
<div class="card"><div class="ic">🤔</div><h3>Incertidumbre</h3><p>Muchos alimentos humanos son dañinos para perros y gatos, y los tutores no siempre saben cuáles.</p></div>
<div class="card"><div class="ic">🔎</div><h3>Información dispersa</h3><p>Hoy se guían por información contradictoria en internet y redes sociales, que rara vez distingue especie o porción.</p></div>
<div class="card"><div class="ic">⚠️</div><h3>Riesgo evitable</h3><p>Ofrecer un alimento dañino puede derivar en intoxicaciones y gastos veterinarios de urgencia.</p></div>
</div></div></section>

<section id="solucion"><div class="w rv">
<h2>Nuestra solución</h2>
<p style="max-width:700px;color:var(--mu)">El tutor fotografía un alimento y recibe, en segundos, orientación sobre si es apto para su perro o gato, qué cantidad se permite y qué efectos puede tener. Simple, rápido y desde el celular.</p>
<div class="grid"><div class="card"><div class="ic">📸</div><h3>Fácil de usar</h3><p>Solo una fotografía.</p></div>
<div class="card"><div class="ic">🤖</div><h3>Con tecnología</h3><p>Inteligencia artificial al servicio del cuidado de tu mascota.</p></div></div>
</div></section>

<section id="como" class="alt"><div class="w rv">
<h2>¿Cómo funciona?</h2>
<div class="grid">
<div class="card step"><em>1</em><div class="ic">📷</div><h3>Fotografías el alimento</h3></div>
<div class="card step"><em>2</em><div class="ic">🧠</div><h3>La app analiza el alimento</h3></div>
<div class="card step"><em>3</em><div class="ic">✅</div><h3>Recibes aptitud, cantidad permitida y posibles efectos</h3></div>
</div></div></section>

<section id="planes"><div class="w rv">
<h2>Planes disponibles</h2>
<div class="grid">
<div class="card plan"><h3>Plan Normal</h3><div class="big">Gratuito</div><ul><li>Identificación de alimentos mediante fotografías</li><li>Si el alimento es apto para perros y gatos</li><li>Cantidad permitida y posibles efectos</li></ul></div>
<div class="card plan pre"><span class="tag">Premium</span><h3>Plan Premium</h3><div class="big">Suscripción mensual</div><p class="note" style="margin:0">Precio por definir</p><ul><li>Todo lo del plan Normal</li><li>Mapa de centros veterinarios cercanos</li><li>Recetas seguras para mascotas</li></ul><button class="btn" onclick="document.getElementById('resultados').scrollIntoView()">Ver interés en Premium</button></div>
</div></div></section>

<section id="beneficios" class="alt"><div class="w rv">
<h2>Beneficios</h2>
<div class="grid">
<div class="card"><div class="ic">😌</div><h3>Más tranquilidad</h3><p>Para los tutores al alimentar a su mascota.</p></div>
<div class="card"><div class="ic">⚡</div><h3>Acceso rápido</h3><p>Información sobre alimentos en segundos.</p></div>
<div class="card"><div class="ic">👆</div><h3>Facilidad de uso</h3><p>Una foto y listo.</p></div>
<div class="card"><div class="ic">💚</div><h3>Bienestar animal</h3><p>Apoyo al cuidado de perros y gatos.</p></div>
<div class="card"><div class="ic">⭐</div><h3>Más con Premium</h3><p>Mapa veterinario y recetas seguras.</p></div>
</div></div></section>

<section><div class="w rv">
<h2>¿Para quién es?</h2>
<div class="card"><div class="ic">📍</div><p>PancitaFeliz está dirigido inicialmente a <b>tutores de perros y gatos de la Región de Coquimbo, Chile</b>.</p></div>
</div></section>

<section id="resultados" class="alt"><div class="w rv">
<h2>Resultados del estudio de mercado</h2>
<p style="color:var(--mu)">Encuesta online a tutores de la Región de Coquimbo: 89 respuestas recibidas, <b>67 casos válidos</b> tras depuración. Muestreo no probabilístico por conveniencia.</p>
<div class="grid" style="margin-bottom:22px">
<div class="card kpi"><b>91,0%</b><span>ha dudado si un alimento humano era dañino para su mascota</span></div>
<div class="card kpi"><b>77,6%</b><span>considera útil o muy útil el escáner por foto</span></div>
<div class="card kpi"><b>83,3%</b><span>valora conocer cantidad y efectos (n = 66)</span></div>
<div class="card kpi"><b>86,2%</b><span>muestra interés 4 o 5 en funciones Premium (n = 65)</span></div>
<div class="card kpi"><b>35,8%</b><span>intención positiva de suscripción (24 de 67)</span></div>
</div>
<div class="card">
<div class="tabs" id="tabs"></div>
<h3 id="gt"></h3><div id="gb"></div><p class="note" id="gn"></p>
</div>
<div class="card" style="margin-top:18px"><h3>Contraste de hipótesis</h3>
<p>H₀: intención de suscripción ≤ 40 % frente a H₁: &gt; 40 %. Resultado: 35,8 % (IC 95 %: 24,3 % a 47,3 %), z = −0,70; p = 0,757. <b>No se rechaza H₀</b>: no hay evidencia de que supere el 40 %.</p>
<p class="note">Ejercicio exploratorio. Recomendación del informe: lanzamiento piloto freemium con prueba temporal de Premium y medir la conversión real antes de escalar.</p></div>
<p class="note">Limitaciones: muestra no probabilística; no se registró especie ni comuna; los resultados orientan un piloto regional y no son generalizables.</p>
</div></section>

<section><div class="w rv"><div class="cta"><h2>Conoce PancitaFeliz</h2><p>Una propuesta pensada para que alimentar a tu mascota sea más seguro.</p><a class="btn" href="#planes">Ver los planes</a></div></div></section>

<footer><b>PancitaFeliz</b> · Aplicación móvil para tutores de perros y gatos de la Región de Coquimbo.<br>Proyecto académico, Marketing II, UCN.</footer>

<script>
var D={
duda:{t:"¿Ha dudado si un alimento humano era dañino? (P3, n = 67)",d:[["Sí, frecuentemente",73.1],["Sí, en algunas ocasiones",17.9],["No, nunca",9.0]]},
fuentes:{t:"Fuentes de consulta (P5, respuesta múltiple)",d:[["Buscadores en internet",77.6],["Herramientas de IA",41.8],["Médico veterinario",20.9],["Redes sociales",19.4],["Familiares o amigos",14.9]],n:"Los porcentajes suman más de 100 % porque se podía marcar más de una opción."},
escaner:{t:"Utilidad del escáner por foto (P6, n = 67)",d:[["Muy útil",56.7],["Útil",20.9],["Neutral",11.9],["Poco útil",6.0],["Nada útil",4.5]]},
premium:{t:"Interés en funciones Premium, 1 a 5 (P8, n = 65)",d:[["5 (muy interesante)",73.8],["4",12.3],["3",7.7],["2",1.5],["1",4.6]]},
pago:{t:"Probabilidad de pagar el Plan Premium (P9, n = 67)",d:[["Definitivamente sí",9.0],["Probablemente sí",26.9],["No estoy seguro(a)",31.3],["Probablemente no",16.4],["Definitivamente no",16.4]]},
precio:{t:"Precio mensual elegido (P10, n = 67)",d:[["$2.001 a $4.000",77.6],["$4.001 o más",19.4],["$1 a $2.000",1.5],["$0 (solo gratis)",1.5]],n:"Cautela: para quienes no pagarían, el tramo $2.001 a $4.000 fue el piso de la escala. El precio queda por validar con una prueba de precios."}};
var N={duda:"Duda previa",fuentes:"Fuentes",escaner:"Escáner",premium:"Interés Premium",pago:"Intención de pago",precio:"Precio"};
var tb=document.getElementById("tabs");
function show(k){
 document.getElementById("gt").textContent=D[k].t;
 document.getElementById("gn").textContent=D[k].n||"";
 var h="";D[k].d.forEach(function(r){h+='<div class="row"><span>'+r[0]+'</span><div class="bar"><i data-w="'+r[1]+'"></i></div><b>'+String(r[1]).replace(".",",")+'%</b></div>'});
 document.getElementById("gb").innerHTML=h;
 setTimeout(function(){document.querySelectorAll(".bar i").forEach(function(e){e.style.width=e.dataset.w+"%"})},50);
 [].forEach.call(tb.children,function(b){b.classList.toggle("on",b.dataset.k===k)});
}
Object.keys(D).forEach(function(k){var b=document.createElement("button");b.textContent=N[k];b.dataset.k=k;b.onclick=function(){show(k)};tb.appendChild(b)});
show("duda");
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)e.target.classList.add("on")})},{threshold:.1});
document.querySelectorAll(".rv").forEach(function(e){io.observe(e)});
</script>
</body>
</html>
"""

# Muestra la página dentro de Streamlit; scrolling=True permite bajar por ella
components.html(PAGINA, height=900, scrolling=True)

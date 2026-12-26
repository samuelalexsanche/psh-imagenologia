"""Genera el sitio de PS&H. Uso: python _build/build.py"""
import json, re, hashlib, html
from pathlib import Path
from urllib.parse import quote
from contenido import *
R = Path(__file__).resolve().parent.parent; N = NEGOCIO; e = html.escape
V = hashlib.md5(b''.join(p.read_bytes() for p in sorted((R/'assets').rglob('*')) if p.suffix in ('.css', '.js', '.mjs', '.bin'))).hexdigest()[:7]
DIR = f"{N['calle']}, {N['colonia']}, {N['cp']} {N['ciudad']}, {N['estado']}"
MAPA = "https://www.google.com/maps/search/?api=1&query=" + quote("PSH Imagen, " + DIR)
corto = lambda x: x.get('c', x['n'])
LOGO = (R/'_build/logo.txt').read_text().split('\n')
def logo(cl=''): return f'<svg class="psh {cl}" viewBox="0 0 273 372" role="img" aria-label="PS&amp;H"><path fill="currentColor" fill-rule="evenodd" d="{LOGO[0]}"/><path class="et" fill-rule="evenodd" d="{LOGO[1]}"/></svg>'
IC = dict(wa="M187.58,144.84l-32-16a8,8,0,0,0-8,.5l-14.69,9.8a40.55,40.55,0,0,1-16-16l9.8-14.69a8,8,0,0,0,.5-8l-16-32A8,8,0,0,0,104,64a40,40,0,0,0-40,40,88.1,88.1,0,0,0,88,88,40,40,0,0,0,40-40A8,8,0,0,0,187.58,144.84ZM152,176a72.08,72.08,0,0,1-72-72A24,24,0,0,1,99.29,80.46l11.48,23L101,118a8,8,0,0,0-.73,7.51,56.47,56.47,0,0,0,30.15,30.15A8,8,0,0,0,138,155l14.61-9.74,23,11.48A24,24,0,0,1,152,176ZM128,24A104,104,0,0,0,36.18,176.88L24.83,210.93a16,16,0,0,0,20.24,20.24l34.05-11.35A104,104,0,1,0,128,24Zm0,192a87.87,87.87,0,0,1-44.06-11.81,8,8,0,0,0-6.54-.67L40,216,52.47,178.6a8,8,0,0,0-.66-6.54A88,88,0,1,1,128,216Z",
 tel="M222.37,158.46l-47.11-21.11-.13-.06a16,16,0,0,0-15.17,1.4,8.12,8.12,0,0,0-.75.56L134.87,160c-15.42-7.49-31.34-23.29-38.83-38.51l20.78-24.71c.2-.25.39-.5.57-.77a16,16,0,0,0,1.32-15.06l0-.12L97.54,33.64a16,16,0,0,0-16.62-9.52A56.26,56.26,0,0,0,32,80c0,79.4,64.6,144,144,144a56.26,56.26,0,0,0,55.88-48.92A16,16,0,0,0,222.37,158.46ZM176,208A128.14,128.14,0,0,1,48,80,40.2,40.2,0,0,1,82.87,40a.61.61,0,0,0,0,.12l21,47L83.2,111.86a6.13,6.13,0,0,0-.57.77,16,16,0,0,0-1,15.7c9.06,18.53,27.73,37.06,46.46,46.11a16,16,0,0,0,15.75-1.14,8.44,8.44,0,0,0,.74-.56L168.89,152l47,21.05h0s.08,0,.11,0A40.21,40.21,0,0,1,176,208Z")
ico = lambda k: f'<svg class="ico" viewBox="0 0 256 256" fill="currentColor" aria-hidden="true"><path d="{IC[k]}"/></svg>'
def wa(msg): return f"https://wa.me/{N['wa_num']}?text=" + quote(msg)
def boton(msg="Hola, vi su página y quiero agendar un estudio.", cl='', cta='general'): return f'<a class="boton {cl}" href="{wa(msg)}" target="_blank" rel="noopener" data-cta="{cta}">{ico("wa")}Agendar por WhatsApp</a>'
NAV = [("estudios/", "Estudios"), ("preparacion.html", "Preparación"), ("preguntas.html", "Preguntas"), ("nosotros.html", "Nosotros"), ("contacto.html", "Contacto")]
def img(f, alt, tam="(min-width:900px) 50vw, 100vw", cl='', carga='lazy', vt=''):
    from PIL import Image
    w, h = Image.open(R/f'assets/img/{f}.webp').size; wm = Image.open(R/f'assets/img/{f}-m.webp').size[0]
    st = f' style="view-transition-name:foto-{vt}"' if vt else ''
    return f'<img class="{cl}" src="@@assets/img/{f}.webp" srcset="@@assets/img/{f}-m.webp {wm}w, @@assets/img/{f}.webp {w}w" sizes="{tam}" width="{w}" height="{h}" alt="{e(alt)}" loading="{carga}" decoding="async"{st}>'
BREVE = {"rayos-x": "Huesos, golpes y tórax", "tomografia": "El cuerpo en cortes delgados", "angiotomografia": "Arterias y venas", "resonancia-magnetica": "Cerebro, columna y articulaciones", "mastografia": "Revisión de la mama", "ultrasonido": "Embarazo, abdomen y más", "densitometria": "Qué tan firmes están tus huesos", "laboratorio": "Sangre y orina"}
# todas las fotos salen recortadas igual (4:3) con _build/modelo/tarjetas.py
def foto(x, alt='', tam="(min-width:900px) 24vw, 48vw", vt=True):
    st = f' style="view-transition-name:foto-{x["slug"]}"' if vt else ''
    return f'<span class="tf fx-{x["slug"]}"{st}><img src="@@assets/img/{x["foto"]}-t.webp" srcset="@@assets/img/{x["foto"]}-tm.webp 480w, @@assets/img/{x["foto"]}-t.webp 960w" sizes="{tam}" width="960" height="720" alt="{e(alt)}" loading="lazy" decoding="async"><i aria-hidden="true"></i></span>'
def tarjeta(x, h='h3', extra=''): return f'<a class="tarj" href="@@estudios/{x["slug"]}.html">{foto(x)}<{h}>{corto(x)}</{h}><p>{extra or BREVE[x["slug"]]}</p></a>'
ORG = {"@type": ["DiagnosticLab", "MedicalClinic"], "@id": URL+"#negocio", "name": N['nombre'], "slogan": N['lema'], "url": URL, "logo": URL+"assets/img/psh-azul.svg", "image": URL+"assets/img/og.jpg",
  "telephone": N['tel_e164'], "email": N['correo'], "address": {"@type": "PostalAddress", "streetAddress": N['calle']+", "+N['colonia'], "addressLocality": N['ciudad'], "addressRegion": N['estado'], "postalCode": N['cp'], "addressCountry": "MX"},
  "availableService": [{"@type": "MedicalTest", "name": x['n'], "url": f"{URL}estudios/{x['slug']}.html"} for x in E]}
def horario(cl=''): return f'<dl class="horario {cl}" data-horario>' + ''.join(f'<div data-dias="{d}" data-abre="{a}" data-cierra="{c}"><dt>{n}</dt><dd>{h}</dd></div>' for n, h, d, a, c in N['horario']) + '</dl>'
def faq(L): return '<div class="faq">' + ''.join(f'<details name="faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in L) + '</div>'
def faq_ld(L): return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in L]}
SITIOS = []
def pagina(ruta, titulo, desc, cuerpo, ld=(), cls='', migas=None, indexar=True):
    pre = '../' * ruta.count('/'); url = URL + (ruta[:-10] if ruta.endswith('index.html') else ruta)
    g = [ORG, {"@type": "WebPage", "@id": url, "url": url, "name": titulo, "description": desc, "inLanguage": "es-MX", "about": {"@id": URL+"#negocio"}}, *ld]
    if migas: g.append({"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i+1, "name": n, "item": URL+u} for i, (n, u) in enumerate(migas)]})
    nav = ''.join(f'<li><a href="@@{u}"{" aria-current=page" if ruta == u or (u == "estudios/" and ruta.startswith("estudios/")) else ""}>{n}</a></li>' for u, n in NAV)
    pies = ''.join(f'<li><a href="@@estudios/{x["slug"]}.html">{corto(x)}</a></li>' for x in E)
    h = f'''<!doctype html>
<html lang="es-MX">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(titulo)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="noindex">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:locale" content="es_MX"><meta property="og:site_name" content="{e(N['nombre'])}"><meta property="og:title" content="{e(titulo)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{URL}assets/img/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#04304F"><link rel="icon" href="@@favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="@@apple-touch-icon.png">
<link rel="preload" href="@@assets/fonts/outfit.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="@@assets/fonts/figtree.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="@@assets/css/sitio.css?v={V}">
<script type="module" src="@@assets/js/app.js?v={V}"></script>
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False)}</script>
</head>
<body class="{cls}" data-base="{pre or './'}" data-v="{V}">
<a class="saltar" href="#contenido">Ir al contenido</a>
<header class="cab"><a class="marca" href="@@./">{logo()}<span><b>Imagenología</b><b>Laboratorio</b></span></a>
<button class="menu" type="button" aria-expanded="false" aria-controls="nav">Menú</button>
<nav id="nav" aria-label="Principal"><ul>{nav}</ul>{boton(cta="menu")}</nav></header>
<main id="contenido">{cuerpo}</main>
<footer class="pie"><div class="pie-g"><div class="pie-m">{logo()}<p>{N['lema']}</p></div>
<div><h2>Estudios</h2><ul class="dos">{pies}</ul></div>
<div><h2>Visítanos</h2><address>{N['calle']}<br>{N['colonia']}, {N['cp']}<br>{N['ciudad']}, {N['estado']}</address><p><a href="{MAPA}" target="_blank" rel="noopener">Cómo llegar</a></p></div>
<div><h2>Contacto</h2><p><a href="tel:{N['tel_e164']}">{N['tel']}</a><br><a href="{wa('Hola, vi su página y tengo una duda.')}" target="_blank" rel="noopener">WhatsApp {N['wa']}</a><br><a href="mailto:{N['correo']}">{N['correo']}</a></p></div></div>
<div class="pie-f"><p>La información de este sitio es general y no sustituye la consulta con tu médico. Las imágenes y los modelos 3D son ilustrativos. Modelo 3D adaptado de <a href="https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html" target="_blank" rel="noopener">BodyParts3D, © The Database Center for Life Science</a>, licencia <a href="https://creativecommons.org/licenses/by/4.0/deed.es" target="_blank" rel="noopener">CC BY 4.0</a>.</p><p><a href="@@aviso-de-privacidad.html">Aviso de privacidad</a></p>
<p class="credito">Página creada por <a href="https://matterasystems.com/" target="_blank" rel="noopener">Mattera Systems</a></p></div></footer>
<div class="barra"><a href="tel:{N['tel_e164']}" data-cta="barra-tel">{ico("tel")}Llamar</a><a class="p" href="{wa('Hola, vi su página y quiero agendar un estudio.')}" target="_blank" rel="noopener" data-cta="barra-wa">{ico("wa")}Agendar</a></div>
</body></html>'''
    p = R/ruta; p.parent.mkdir(exist_ok=True); p.write_text(h.replace('@@./', pre or './').replace('@@', pre), encoding='utf-8', newline='\n')
    if indexar: SITIOS.append((url, titulo, desc))
CIERRE = lambda t, m, msg: f'<section class="cierre"><div class="destello" aria-hidden="true"></div><h2>{t}</h2><p>{m}</p>{boton(msg, "claro", "cierre")}<p class="alt">o llama al <a href="tel:{N["tel_e164"]}">{N["tel"]}</a></p></section>'

# ---------- inicio
CAPAS = [("rayos-x", "Rayos X", "Muestran tus huesos en una sola toma."), ("tomografia", "Tomografía", "Ve tu cuerpo en rebanadas, una por una."), ("angiotomografia", "Angiotomografía", "Sigue el camino de tu sangre."), ("resonancia-magnetica", "Resonancia", "Muestra cerebro, órganos y músculo. Sin túnel cerrado."), ("densitometria", "Densitometría", "Mide qué tan firmes están tus huesos.")]
story = ''.join(f'<div class="paso"><h2>{t}</h2><p>{p}</p><div class="acc"><a class="boton claro" href="@@estudios/{s}.html">Conocer este estudio</a></div></div>' for s, t, p in CAPAS)
capas = ''.join(f'<button type="button" aria-pressed="false">{t}</button>' for _, t, _ in CAPAS)
ORDEN = ["rayos-x", "ultrasonido", "laboratorio", "mastografia", "tomografia", "resonancia-magnetica", "angiotomografia", "densitometria"]
D = {x['slug']: x for x in E}
TEL = '<rect x="104" y="10" width="112" height="220" rx="20" fill="#04304F"/><rect x="111" y="18" width="98" height="204" rx="13" fill="#E3F2FA"/>'
P1 = f'<svg viewBox="0 0 320 230" aria-hidden="true">{TEL}<g class="s-hoja"><rect x="128" y="62" width="72" height="92" rx="8" fill="#0092B8"/><rect x="134" y="68" width="60" height="80" rx="4" fill="#fff"/><path d="M142 82h28M142 94h44M142 106h44M142 118h36" stroke="#005E9E" stroke-width="4" stroke-linecap="round"/><path d="M164 138c6-9 9 5 14-3 2-3 5 1 8-1" stroke="#E0183C" stroke-width="2.5" fill="none" stroke-linecap="round"/></g><path class="s-pal" d="M178 168l6 6 11-13" stroke="#0092B8" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round" pathLength="1"/></svg>'
P2 = f'<svg viewBox="0 0 320 230" aria-hidden="true">{TEL}' + ''.join(f'<g class="s-fila" style="--i:{i}"><rect x="{58+i*14}" y="{40+i*54}" width="190" height="44" rx="14" fill="#fff" stroke="#BBDDEC" stroke-width="2"/><circle cx="{82+i*14}" cy="{62+i*54}" r="12" fill="#005E9E"/><path d="M{76+i*14} {62+i*54}l4 5 8-9" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="{104+i*14}" y="{69+i*54}">{t}</text></g>' for i, t in enumerate(["Estudio", "Precio", "Preparación"])) + '</svg>'
P3 = '<svg viewBox="0 0 320 230" aria-hidden="true"><g fill="none" stroke="#BBDDEC" stroke-width="14" stroke-linecap="round"><path d="M34 176L286 92M96 72l68 146M196 48l52 152"/></g><path class="s-ruta" pathLength="1" d="M44 173L139 141" stroke="#E0183C" stroke-width="5" fill="none" stroke-linecap="round"/><ellipse class="s-onda" cx="160" cy="138" rx="34" ry="12" fill="none" stroke="#0092B8" stroke-width="4"/><g class="s-pin"><path d="M160 138c-30-38-44-56-44-78a44 44 0 0 1 88 0c0 22-14 40-44 78z" fill="#005E9E"/><circle cx="160" cy="60" r="19" fill="#fff"/></g></svg>'
pagina('index.html', "Imagenología y laboratorio en Guadalajara | PS&H", "Rayos X, tomografía, resonancia de campo abierto, mastografía, ultrasonido, densitometría y laboratorio clínico en Monraz, Guadalajara. Agenda por WhatsApp.", f'''
<section class="escena" data-explora><canvas data-cuerpo="explora" aria-hidden="true"></canvas>
<div class="textos"><div class="paso activo"><h1>Tu cuerpo, capa por capa</h1><p>Estudios de imagen y laboratorio clínico en Monraz, Guadalajara.</p><div class="acc">{boton(cl="claro", cta="hero")}<a class="liga" href="#estudios">Ver los 8 estudios</a></div></div>{story}</div>
<div class="toca"><p id="toca">Toca un estudio y mira qué revisa</p><div class="capas" role="group" aria-labelledby="toca">{capas}</div></div></section>
<section class="ancho estudios" id="estudios"><h2>¿Qué estudio te pidieron?</h2><p class="intro">Elige el que viene en tu orden.</p><ul class="fotos">{"".join(f"<li>{tarjeta(D[s])}</li>" for s in ORDEN)}</ul></section>
<section class="agenda"><div class="ancho"><h2>Agendar es así de fácil</h2><ol data-ve><li>{P1}<h3>Manda tu orden</h3><p>Tómale una foto y envíala por WhatsApp.</p></li><li>{P2}<h3>Te confirmamos</h3><p>Estudio, precio y cómo prepararte.</p></li><li>{P3}<h3>Ven a tu cita</h3><p>Trae tu orden y tus estudios anteriores.</p></li></ol><div class="acc">{boton("Hola, vi su página. Quiero enviarles mi orden médica para cotizar.", cta="pasos")}<a class="liga azul" href="@@preparacion.html">Ver cómo prepararme</a></div></div></section>
<section class="sangre"><canvas data-efecto="celulas" aria-hidden="true"></canvas><div><h2>También analizamos tu muestra</h2><p>Sangre y orina, para saber cómo trabajan tus riñones, tu hígado y tus defensas.</p><a class="boton claro" href="@@estudios/laboratorio.html">Conocer el laboratorio</a></div></section>
<section class="lugar"><div class="mapa"><iframe title="Mapa de PS&amp;H en Guadalajara" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q={quote(DIR)}&amp;z=16&amp;output=embed"></iframe></div><div class="lugar-t"><h2>Estamos en Monraz</h2><address>{N['calle']}<br>{N['colonia']}, {N['cp']} {N['ciudad']}</address>{horario()}<p class="estado" data-estado hidden></p><a class="liga azul" href="{MAPA}" target="_blank" rel="noopener">Cómo llegar</a></div></section>
{CIERRE("Mándanos tu orden", "Te decimos si hacemos el estudio, cuánto cuesta y cómo prepararte.", "Hola, vi su página. Quiero enviarles mi orden médica para cotizar.")}''',
 ld=[{"@type": "WebSite", "@id": URL+"#sitio", "name": N['nombre'], "url": URL, "inLanguage": "es-MX"}], cls='p-inicio')

# ---------- estudios
pagina('estudios/index.html', "Estudios de imagen y laboratorio | PS&H Guadalajara", "Los ocho servicios de PS&H en Guadalajara: rayos X, tomografía, angiotomografía, resonancia abierta, mastografía, ultrasonido, densitometría y laboratorio.", f'''
<section class="ancho cabeza"><h1>Estudios</h1><div class="destello osc" aria-hidden="true"></div><p class="intro">Si no estás seguro de cuál es el tuyo, busca por lo que tu médico quiere revisar.</p>
<div class="filtro" role="group" aria-label="Filtrar por zona">{"".join(f'<button type="button" aria-pressed="{str(k=="todo").lower()}" data-filtro="{k}">{t}</button>' for k,t in [("todo","Todos"),("hueso","Huesos y articulaciones"),("cabeza","Cabeza"),("torax","Tórax y corazón"),("abdomen","Abdomen"),("mujer","Mama y embarazo"),("sangre","Sangre y orina")])}</div></section>
<section class="ancho catalogo fotos">{"".join(f'<article data-zonas="{z}">{tarjeta(D[s], "h2", D[s]["lead"])}</article>' for s,z in [("rayos-x","hueso torax"),("tomografia","hueso cabeza torax abdomen"),("resonancia-magnetica","hueso cabeza abdomen"),("angiotomografia","cabeza torax abdomen"),("ultrasonido","abdomen mujer hueso"),("mastografia","mujer"),("densitometria","hueso"),("laboratorio","sangre")])}</section>
{CIERRE("¿No encuentras tu estudio?", "Envía una foto de tu orden y te confirmamos si lo hacemos.", "Hola, no encontré mi estudio en la página. ¿Me ayudan?")}''', migas=[("Inicio", ""), ("Estudios", "estudios/")])

DEMO = {
 'tomografia': '''<section class="demo oscuro cortes" data-cortes><div class="visor"><div class="corte" role="img" aria-label="Corte horizontal del cuerpo, generado a partir de un modelo"></div></div><div><h2>Recorre los cortes</h2><p>Mueve el control de la cabeza a la cadera. El corte que ves es el que el haz está cruzando en el cuerpo de arriba.</p><label for="r-corte">Altura del corte: <output>tórax</output></label><input id="r-corte" type="range" min="0" max="47" value="20"><p class="nota">Imagen generada de un modelo 3D. No es el estudio de un paciente.</p></div></section>''',
 'densitometria': '''<section class="demo oscuro poro" data-hueso><canvas data-efecto="hueso" aria-hidden="true"></canvas><div><h2>Así se ve perder hueso</h2><p>Por dentro, el hueso es una malla. Con los años puede adelgazarse sin que lo notes. Mueve el control para comparar.</p><label for="r-hueso">Densidad: <output>hueso firme</output></label><input id="r-hueso" type="range" min="0" max="100" value="85"><p class="nota">Representación ilustrativa.</p></div></section>''',
 'laboratorio': '<section class="demo ancho tubos" data-tubos><h2>¿Por qué los tubos son de colores?</h2><p class="intro">Cada tapa indica qué lleva el tubo por dentro y para qué análisis sirve. Toca uno.</p><div class="gradilla" role="tablist" aria-label="Color de la tapa">' + ''.join(f'<button role="tab" type="button" id="tb{i}" aria-controls="tp{i}" aria-selected="{str(i==0).lower()}" tabindex="{0 if i==0 else -1}" style="--c:{c}"><i aria-hidden="true"></i><span>{n}</span></button>' for i,(n,c,_,_) in enumerate(TUBOS)) + '</div><div class="tubo-t">' + ''.join(f'<div role="tabpanel" id="tp{i}" aria-labelledby="tb{i}"{"" if i==0 else " hidden"}><h3>{a}</h3><p>{b}</p></div>' for i,(_,_,a,b) in enumerate(TUBOS)) + '</div></section>',
 'angiotomografia': '<section class="demo ancho elige" data-vasos><h2>Dos caminos distintos</h2><p class="intro">Las arterias llevan sangre del corazón al cuerpo. Las venas la regresan. Elige qué ver en el modelo.</p><div class="filtro" role="group" aria-label="Vasos visibles"><button type="button" aria-pressed="true" data-v="todo">Arterias y venas</button><button type="button" aria-pressed="false" data-v="art">Solo arterias</button><button type="button" aria-pressed="false" data-v="ven">Solo venas</button></div></section>',
}
HERO = {'mastografia': f'<div class="lupa" data-lupa>{img("mastografia", D["mastografia"]["alt"], "100vw", carga="eager")}<div class="lente" aria-hidden="true"></div></div>', 'ultrasonido': '<canvas data-efecto="ultrasonido" aria-hidden="true"></canvas>', 'laboratorio': '<canvas data-efecto="celulas" aria-hidden="true"></canvas>'}
PISTA = {'rayos-x': "Pasa el cursor o el dedo sobre el cuerpo", 'tomografia': "Arrastra para girar", 'angiotomografia': "Arrastra para girar", 'resonancia-magnetica': "Arrastra para girar", 'densitometria': "Arrastra para girar", 'mastografia': "Pasa el cursor o el dedo para acercar", 'ultrasonido': "Mueve el cursor o el dedo para mover el transductor"}
for i, x in enumerate(E):
    s = x['slug']; ot = [E[(i+n) % 8] for n in (1, 2, 4, 6)]; nom = corto(x)
    media = HERO.get(s) or f'<canvas data-cuerpo="{s}" aria-hidden="true"></canvas>'
    demo = DEMO.get(s, '')
    uso = f'<section class="ancho sirve v{i%2}"><div class="sirve-f fotos"><div class="tarj">{foto(x, x["alt"], "(min-width:900px) 48vw, 100vw")}</div></div><div class="sirve-t"><h2>Qué es</h2><p class="grande">{x["que"]}</p></div><div class="sirve-u"><h2>Cuándo se pide</h2><ul>{"".join(f"<li>{u}</li>" for u in x["usos"])}</ul></div></section>'
    pagina(f'estudios/{s}.html', f"{x['t']} | PS&H", x['d'], f'''
<section class="heroe h-{s}">{media}<div class="heroe-t"><nav class="migas" aria-label="Ruta"><a href="@@estudios/">Estudios</a></nav><h1>{x["n"]}</h1><div class="destello" aria-hidden="true"></div><p>{x["lead"]}</p>{boton(f"Hola, quiero agendar: {x['n']}.", "claro", "hero-"+s)}</div>{f'<p class="pista{" gira" if "girar" in PISTA[s] else ""}">{PISTA[s]}</p>' if s in PISTA else ''}</section>
{uso}{demo}
<section class="ancho pasos"><h2>Cómo es el estudio</h2><ol>{"".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in x["pasos"])}</ol></section>
<section class="prepara"><div class="ancho"><div><h2>Antes de tu cita</h2><ul class="checa">{"".join(f'<li><label><input type="checkbox"><span>{p}</span></label></li>' for p in x["prep"])}</ul><p class="nota">Son indicaciones generales. Las tuyas te las confirmamos al agendar.</p></div><div class="avisa"><h2>Avísanos si</h2><ul>{"".join(f"<li>{a}</li>" for a in x["avisa"])}</ul></div></div></section>
<section class="ancho dudas"><h2>Dudas frecuentes</h2>{faq(x["faq"])}</section>
<nav class="ancho otros" aria-label="Otros estudios"><h2>Otros estudios</h2><ul class="fotos">{"".join(f"<li>{tarjeta(o)}</li>" for o in ot)}</ul></nav>
{CIERRE("Agenda tu " + ("estudio de rayos X" if s == "rayos-x" else "análisis" if s == "laboratorio" else nom[0].lower()+nom[1:]), "Envía una foto de tu orden y te confirmamos horario, precio y preparación.", f"Hola, quiero agendar: {x['n']}.")}''',
    ld=[{"@type": "MedicalTest", "@id": f"{URL}estudios/{s}.html#estudio", "name": x['n'], "description": x['que'], "url": f"{URL}estudios/{s}.html"}, faq_ld(x['faq'])], migas=[("Inicio", ""), ("Estudios", "estudios/"), (nom, f"estudios/{s}.html")], cls='p-estudio')

# ---------- preparación
pagina('preparacion.html', "Cómo prepararte para tu estudio | PS&H Guadalajara", "Ayuno, vejiga llena, ropa sin metal: la preparación de cada estudio de imagen y laboratorio en PS&H Guadalajara, en una lista que puedes enviar.", f'''
<section class="ancho cabeza"><h1>Cómo prepararte</h1><div class="destello osc" aria-hidden="true"></div><p class="intro">Elige tu estudio, marca lo que ya tienes listo y manda la lista a quien te acompaña.</p></section>
<section class="ancho prep" data-prep><div class="prep-n" role="group" aria-label="Estudio">{"".join(f'<a href="#{x["slug"]}">{corto(x)}</a>' for x in E)}</div><div class="prep-c">{"".join(f'<article id="{x["slug"]}"><h2>{x["n"]}</h2><ul class="checa">{"".join(f"<li><label><input type=checkbox><span>{p}</span></label></li>" for p in x["prep"])}</ul><h3>Avísanos si</h3><ul class="simple">{"".join(f"<li>{a}</li>" for a in x["avisa"])}</ul><button type="button" class="liga azul" data-copia hidden>Copiar esta lista</button></article>' for x in E)}</div></section>
<p class="ancho nota">Son indicaciones generales. Las de tu estudio te las confirmamos al agendar, y siempre manda lo que diga tu médico.</p>
{CIERRE("¿Tienes duda con tu preparación?", "Escríbenos antes de venir. Es mejor preguntar que repetir el estudio.", "Hola, tengo una duda sobre la preparación de mi estudio.")}''', migas=[("Inicio", ""), ("Preparación", "preparacion.html")])
pagina('preguntas.html', "Preguntas frecuentes | PS&H Imagenología Laboratorio", "Orden médica, precios, claustrofobia, embarazo, facturación y diferencias entre estudios. Respuestas claras de PS&H Imagenología Laboratorio en Guadalajara.", f'''
<section class="ancho cabeza"><h1>Preguntas frecuentes</h1><div class="destello osc" aria-hidden="true"></div></section><section class="ancho dudas sola">{faq(FAQ)}</section>
{CIERRE("¿Te quedó otra duda?", "Escríbenos y te respondemos en horario de atención.", "Hola, tengo una duda.")}''', ld=[faq_ld(FAQ)], migas=[("Inicio", ""), ("Preguntas", "preguntas.html")])
pagina('nosotros.html', "Nosotros | PS&H Imagenología Laboratorio, Guadalajara", "PS&H Imagenología Laboratorio reúne estudios de imagen y análisis clínicos en la colonia Monraz de Guadalajara. Especialistas en el diagnóstico.", f'''
<section class="heroe h-nosotros"><canvas data-cuerpo="nosotros" aria-hidden="true"></canvas><div class="heroe-t"><h1>Especialistas en el diagnóstico</h1><div class="destello" aria-hidden="true"></div><p>Imagen y laboratorio, para que tu médico tenga con qué decidir.</p></div></section>
<section class="ancho sobre"><p class="grande">PS&amp;H Imagenología Laboratorio está en la colonia Monraz, en Guadalajara. Hacemos rayos X, tomografía multicorte, angiotomografía, resonancia magnética de campo abierto, mastografía, ultrasonido de alta definición, densitometría y análisis de laboratorio.</p><div class="sobre-d"><div><h2>La forma y el funcionamiento</h2><p>Un estudio de imagen muestra cómo se ve un órgano. Un análisis dice cómo trabaja. Muchos diagnósticos necesitan los dos.</p></div><div><h2>Un equipo sin túnel</h2><p>La resonancia es de campo abierto. Si los espacios cerrados te dan ansiedad, <a href="@@estudios/resonancia-magnetica.html">conoce cómo es</a>.</p></div></div></section>
<section class="ancho falta"><h2>Quién te atiende</h2><p>Aquí van la foto del equipo, el nombre y la cédula del responsable sanitario y de los especialistas.</p><p class="pend">Pendiente: datos y fotos del cliente</p></section>
{CIERRE("Ven a hacerte tu estudio", DIR + ".", "Hola, vi su página y quiero agendar un estudio.")}''', migas=[("Inicio", ""), ("Nosotros", "nosotros.html")], cls='p-estudio')
pagina('contacto.html', "Contacto y citas | PS&H Imagenología Laboratorio", f"Agenda tu estudio en PS&H: WhatsApp {N['wa']}, teléfono {N['tel']}. Estamos en Diagonal Golfo de Cortés 4114, Monraz, Guadalajara.", f'''
<section class="contacto"><div class="cont-t"><h1>Agenda tu estudio</h1><div class="destello" aria-hidden="true"></div><p>Llena esto y se abre WhatsApp con tu mensaje listo. Tú decides si lo envías.</p><dl class="datos"><div><dt>WhatsApp</dt><dd><a href="{wa('Hola, vi su página y quiero agendar un estudio.')}" target="_blank" rel="noopener">{N['wa']}</a></dd></div><div><dt>Teléfono</dt><dd><a href="tel:{N['tel_e164']}">{N['tel']}</a></dd></div><div><dt>Correo y facturación</dt><dd><a href="mailto:{N['correo']}">{N['correo']}</a></dd></div></dl></div>
<form class="cita" novalidate data-wa="{N['wa_num']}"><p class="c"><label for="f-n">Tu nombre</label><input id="f-n" name="nombre" autocomplete="name" required aria-describedby="e-n"><span class="err" id="e-n" hidden>Escribe tu nombre para saber quién agenda.</span></p>
<p class="c"><label for="f-e">Estudio</label><select id="f-e" name="estudio" required aria-describedby="e-e"><option value="">Elige uno</option>{"".join(f"<option>{x['n']}</option>" for x in E)}<option>No estoy seguro, tengo una orden</option></select><span class="err" id="e-e" hidden>Elige un estudio, o la última opción si no sabes cuál.</span></p>
<p class="c"><label for="f-d">Día que prefieres <small>(opcional)</small></label><input id="f-d" name="dia" type="date" aria-describedby="e-d"><span class="err" id="e-d" hidden>Los domingos está cerrado. Elige otro día.</span></p>
<fieldset class="c"><legend>Horario que te acomoda</legend><label><input type="radio" name="hora" value="por la mañana" checked>Mañana</label><label><input type="radio" name="hora" value="por la tarde">Tarde</label></fieldset>
<p class="c"><label for="f-m">Algo que debamos saber <small>(opcional)</small></label><textarea id="f-m" name="nota" rows="3"></textarea></p>
<button class="boton" type="submit">{ico("wa")}Abrir WhatsApp</button><p class="nota">Esta página no guarda tus datos. <a href="@@aviso-de-privacidad.html">Aviso de privacidad</a></p></form></section>
<section class="lugar"><div class="mapa"><iframe title="Mapa de PS&amp;H en Guadalajara" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q={quote(DIR)}&amp;z=16&amp;output=embed"></iframe></div><div class="lugar-t"><h2>Dónde estamos</h2><address>{N['calle']}<br>{N['colonia']}, {N['cp']} {N['ciudad']}</address>{horario()}<p class="estado" data-estado hidden></p><a class="liga azul" href="{MAPA}" target="_blank" rel="noopener">Cómo llegar</a></div></section>''', migas=[("Inicio", ""), ("Contacto", "contacto.html")])
pagina('aviso-de-privacidad.html', "Aviso de privacidad | PS&H", "Aviso de privacidad de PS&H Imagenología Laboratorio.", '''<section class="ancho cabeza"><h1>Aviso de privacidad</h1><p class="intro">Este sitio no guarda los datos que escribes en el formulario de citas: solo prepara un mensaje que tú decides enviar por WhatsApp.</p><p class="pend">Pendiente: texto del aviso de privacidad del cliente</p></section>''', indexar=False)
pagina('404.html', "Página no encontrada | PS&H", "La página que buscas no existe.", '''<section class="ancho cabeza"><h1>No encontramos esta página</h1><p class="intro">Puede que el enlace haya cambiado. Busca tu estudio en la lista o vuelve al inicio.</p><p><a class="boton" href="@@estudios/">Ver estudios</a></p></section>''', indexar=False)
p404 = R/'404.html'; p404.write_text(p404.read_text(encoding='utf-8').replace('<meta charset="utf-8">', '<meta charset="utf-8"><base href="/psh-imagenologia/">'), encoding='utf-8')
(R/'robots.txt').write_text("# Vista previa: no indexar hasta que el cliente apruebe\nUser-agent: *\nDisallow: /\n")
(R/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{u}</loc><lastmod>2026-12-26</lastmod></url>\n' for u, _, _ in SITIOS) + '</urlset>\n', encoding='utf-8')
(R/'llms.txt').write_text(f"# {N['nombre']}\n\n> Centro de estudios de imagen y laboratorio clínico en {DIR}. WhatsApp {N['wa']}, teléfono {N['tel']}.\n\n## Páginas\n\n" + ''.join(f"- [{t}]({u}): {d}\n" for u, t, d in SITIOS), encoding='utf-8')
(R/'favicon.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 440"><rect width="440" height="440" rx="96" fill="#04304F"/><g transform="translate(84 34)"><path fill="#fff" fill-rule="evenodd" d="{LOGO[0]}"/><path fill="#22B5DE" fill-rule="evenodd" d="{LOGO[1]}"/></g></svg>')
(R/'.nojekyll').write_text('')
print(len(SITIOS)+2, 'páginas, v', V)

const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const base = document.body.dataset.base, v = document.body.dataset.v, pideCalma = matchMedia('(prefers-reduced-motion: reduce)').matches;
/* si el teléfono pide menos movimiento se respeta, pero la persona puede activar las animaciones aquí */
let activadas = false; try { activadas = localStorage.getItem('animaciones') === '1'; } catch {}
const quieto = pideCalma && !activadas;
if (pideCalma) {
  if (activadas) for (const h of document.styleSheets) { try { for (const r of h.cssRules) if (r.media && /reduced-motion/.test(r.media.mediaText)) r.media.mediaText = /no-preference/.test(r.media.mediaText) ? 'all' : 'not all'; } catch {} }
  const b = document.createElement('button'); b.type = 'button'; b.className = 'anima'; b.textContent = activadas ? 'Quitar animaciones' : 'Activar animaciones';
  b.onclick = () => { try { activadas ? localStorage.removeItem('animaciones') : localStorage.setItem('animaciones', '1'); location.reload(); } catch { b.textContent = 'Tu navegador no lo permite'; } };
  ((!activadas && document.querySelector('.escena,.heroe')) || document.querySelector('.pie-f')).append(b);
}
const movil = () => innerWidth <= 820, lim = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), mez = (a, b, t) => a + (b - a) * t, sua = t => t * t * (3 - 2 * t);
const traer = m => import(`./${m}.js?v=${v}`);

/* menú */
const cab = $('.cab'), men = $('.menu'), nav = $('#nav');
const abrir = si => { cab.classList.toggle('abre', si); men.setAttribute('aria-expanded', si); men.textContent = si ? 'Cerrar' : 'Menú'; document.documentElement.style.overflow = si ? 'hidden' : ''; };
men.onclick = () => abrir(!cab.classList.contains('abre'));
addEventListener('keydown', e => { if (e.key === 'Escape' && cab.classList.contains('abre')) { abrir(false); men.focus(); } });
nav.addEventListener('click', e => { if (e.target.closest('a')) abrir(false); });
matchMedia('(min-width:1081px)').addEventListener('change', () => abrir(false));

/* horario de hoy, con la hora de Guadalajara */
const ahora = new Date(new Date().toLocaleString('en-US', { timeZone: 'America/Mexico_City' })), dia = ahora.getDay(), hm = ahora.getHours() * 60 + ahora.getMinutes(), min = s => s.split(':').reduce((a, b) => a * 60 + +b, 0);
$$('[data-horario]').forEach(h => { for (const f of h.children) { const [a, b] = f.dataset.dias.split('-').map(Number); if (dia < a || dia > (b ?? a)) continue; f.classList.add('hoy'); const p = h.parentElement.querySelector('[data-estado]'), { abre, cierra } = f.dataset; p.hidden = false;
  p.textContent = !abre ? 'Hoy está cerrado. Déjanos tu mensaje.' : hm < min(abre) ? `Hoy abre a las ${abre.replace(/^0/, '')}` : hm < min(cierra) ? `Abierto ahora, hasta las ${cierra}` : 'Ya cerró por hoy. Déjanos tu mensaje.'; } });

/* cuerpo 3D: [piel, hueso, arterias, venas, tejido]. rayo = hueso translúcido, anillo = tomógrafo */
const V = {
  inicio: { A: [.95, 0, 0, 0, 0], B: [.60, .5, 1, 1, 0], d: 2.35, fy: .06, ry: -.28, rx: .13, anillo: 1 }, hueso: { A: [.42, 1, 0, 0, 0], d: 2.3, fy: .08, ry: .30 },
  cortes: { A: [.95, .45, 1, 0, .8], d: 3.0, fy: -.02, ry: -.55, rx: .30, cut: 1, anillo: 1 }, vasos: { A: [.5, .22, 1, 1, 0], d: 1.95, fy: .12, ry: .25 },
  tejido: { A: [.55, .12, 0, 0, 1], d: 2.0, fy: .16, ry: -.45 }, densidad: { A: [.35, 1, 0, 0, 0], d: 1.75, fy: -.17, ry: .35, dens: 1 } };
const encuadre = e => { const m = movil() && !(innerHeight <= 500 && innerWidth > innerHeight); if (m && e === V.inicio) return { rayo: 1, ...e, ox: 0, d: 3.25, fy: -.15 }; return { rayo: 1, ...e, ox: m ? 0 : .42, fy: (e.fy || 0) - (m ? .19 * e.d / 2.85 : 0), d: e.d * (m ? 1.16 : Math.max(1, 1.72 * (innerHeight - cab.offsetHeight) / innerWidth)) }; };

/* portada: cada botón pasa el anillo por el cuerpo y deja ver otra capa */
async function explora(c) {
  const sec = $('[data-explora]'), pasos = $$('.paso', sec), bot = $$('.capas button', sec), O = [V.inicio, V.hueso, V.cortes, V.vasos, V.tejido, V.densidad]; let de = 0, a = 0, k = 1, api, ult = 0;
  const ve = i => { if (i === a) i = 0; de = a; a = i; k = quieto ? 1 : 0; pasos.forEach((x, n) => { x.classList.toggle('activo', n === i); x.inert = n !== i; }); bot.forEach((b, n) => b.setAttribute('aria-pressed', n + 1 === i)); if (quieto && api) api.pintar(4000); };
  pasos.forEach((x, n) => { x.inert = n > 0; }); bot.forEach((b, n) => b.onclick = () => { ve(n + 1); if (movil()) b.parentElement.scrollTo({ left: b.offsetLeft - 20, behavior: quieto ? 'auto' : 'smooth' }); });
  const { crearCuerpo } = await traer('cuerpo'); api = await crearCuerpo(c, encuadre(V.inicio), { movil: movil(), quieto, base }); if (!api) return;
  api.antes = t => {
    const dt = Math.min(.12, t - (ult || t)); ult = t; if (k < 1) k = Math.min(1, k + dt / 1.7);
    const x = encuadre(O[de]), y = encuadre(O[a]), e = api.e, q = sua(k), va = quieto ? -.04 : a === 0 ? -.07 + Math.sin(t * .55) * (movil() ? .13 : .19) : a === 2 ? .06 + Math.sin(t * .6) * .42 : .7;
    for (const w of ['d', 'fy', 'ox', 'ry', 'rx', 'cut', 'dens']) e[w] = mez(x[w] || 0, y[w] || 0, q);
    if (k < 1) { const v = de === 0 ? V.inicio.B : x.A, z = de === 0 ? lim(k * 4) : 1; e.A = v.map((n, m) => mez(x.A[m], n, z)); e.B = y.B || y.A; e.plano = mez(.70, a === 0 || a === 2 ? va : -.64, q); e.anillo = a === 0 || a === 2 ? 1 : lim((1 - k) * 5); e.foco = 9;
      if (a === 0) e.A = k > .7 ? e.A.map((n, m) => mez(n, y.A[m], (k - .7) / .3)) : e.A;
    } else { e.A = y.A; e.B = y.B || y.A; e.plano = va; e.anillo = y.anillo || 0;  if (!e.anillo) e.plano = 2; }
  };
  if (quieto) api.pintar(4000);
}
async function modelo(c, modo) {
  const { crearCuerpo } = await traer('cuerpo'), sec = c.parentElement;
  const ini = { 'rayos-x': { A: [1, 0, 0, 0, 0], B: [.30, 1, 0, 0, 0], d: 2.3, fy: .10, ry: 0, vaiven: .12 }, tomografia: { ...V.cortes }, angiotomografia: { ...V.vasos }, 'resonancia-magnetica': { ...V.tejido }, densitometria: { ...V.densidad, d: 1.9 }, nosotros: { anillo: 1, rx: .13, A: [.95, 0, 0, 0, 0], B: [.55, .3, .8, .8, .8], d: 2.5, fy: .06, ry: .3 } }[modo];
  const api = await crearCuerpo(c, encuadre(ini), { movil: movil(), quieto, base }); if (!api) return;
  if (modo === 'rayos-x') {
    api.sinArrastre = true; const b = () => c.getBoundingClientRect(); let p = null, x = b().width * (movil() ? .5 : .71), y = b().height * (movil() ? .3 : .42);
    const mv = e => { const r = b(); p = [e.clientX - r.left, e.clientY - r.top]; if (quieto) api.pintar(4000); }; c.addEventListener('pointermove', mv); c.addEventListener('pointerdown', mv); c.addEventListener('pointerleave', () => { p = null; });
    api.antes = t => { const r = b(), m = p || [r.width * (movil() ? .5 : .71) + Math.sin(t * .6) * r.width * .05, r.height * (movil() ? .3 : .44) + Math.cos(t * .47) * r.height * .16]; const k = quieto ? 1 : p ? .22 : .05; x += (m[0] - x) * k; y += (m[1] - y) * k; api.e.lente = [x, y, Math.min(r.width, r.height) * (movil() ? .30 : .27)]; };
  } else if (modo === 'tomografia') {
    // el control de cortes mueve el plano del modelo
    const sc = $('[data-cortes]'), r = $('input', sc), im = $('.corte', sc), o = $('output', sc), nom = i => i < 10 ? 'cabeza' : i < 14 ? 'cuello' : i < 26 ? 'tórax' : i < 33 ? 'abdomen' : i < 43 ? 'cadera' : 'muslos'; let y = 0;
    const pon = () => { const i = +r.value; im.style.backgroundPosition = `${(i % 8) / 7 * 100}% ${Math.floor(i / 8) / 5 * 100}%`; o.textContent = nom(i); r.setAttribute('aria-valuetext', nom(i)); y = .555 - i * 1.055 / 47; }; r.oninput = pon; pon();
    let auto = !quieto, dir = 1, u = 0; r.addEventListener('pointerdown', () => { auto = false; }); r.addEventListener('keydown', () => { auto = false; });
    if (auto) { const g = ms => { if (!auto) return; if (ms - u > 130) { u = ms; const q = sc.getBoundingClientRect(); if (q.top < innerHeight && q.bottom > 0) { let n = +r.value + dir; if (n > 40 || n < 2) dir = -dir; r.value = n; pon(); } } requestAnimationFrame(g); }; requestAnimationFrame(g); }
    let z = 0; api.antes = t => { const m = auto && scrollY < innerHeight * .6 ? .08 + Math.sin(t * .5) * .40 : y; z += (m - z) * .1; api.e.foco = z; api.e.plano = z; api.e.B = api.e.A; };
  } else if (modo === 'angiotomografia') {
    const bs = $$('[data-vasos] button'), M = { todo: [1, 1], art: [1, .0], ven: [.0, 1] }; let m = M.todo;
    bs.forEach(b => b.onclick = () => { bs.forEach(x => x.setAttribute('aria-pressed', x === b)); m = M[b.dataset.v]; c.scrollIntoView({ behavior: quieto ? 'auto' : 'smooth', block: 'end' }); if (quieto) { api.e.A = [.5, .1, ...m, 0]; api.pintar(4000); } });
    api.antes = () => { const A = api.e.A.slice(); A[2] += (m[0] - A[2]) * .07; A[3] += (m[1] - A[3]) * .07; api.e.A = A; };
  } else if (modo === 'nosotros') { api.antes = t => { api.e.plano = quieto ? .05 : .05 + Math.sin(t * .4) * .42; }; }
  if (quieto) api.pintar(4000);
}
const cerca = (el, f) => { const o = new IntersectionObserver(([x]) => { if (x.isIntersecting) { o.disconnect(); f(); } }, { rootMargin: '500px' }); o.observe(el); };
$$('[data-cuerpo]').forEach(c => c.dataset.cuerpo === 'explora' ? explora(c) : modelo(c, c.dataset.cuerpo));
$$('[data-efecto]').forEach(c => cerca(c, async () => { const F = await traer('efectos'), k = c.dataset.efecto, api = F[k](c, quieto);
  if (k === 'hueso' && api) { const s = c.parentElement, r = $('input', s), o = $('output', s), p = () => { const x = r.value / 100; api(x); o.textContent = x > .66 ? 'hueso firme' : x > .33 ? 'osteopenia' : 'osteoporosis'; r.setAttribute('aria-valuetext', o.textContent); }; r.oninput = p; p(); } }));

/* lupa de mastografía */
$$('[data-lupa]').forEach(l => { const im = $('img', l), le = $('.lente', l), Z = 2.1; let m = null, x, y, vis = false;
  const pinta = () => { const L = l.getBoundingClientRect(), I = im.getBoundingClientRect(), k = Math.max(I.width / im.naturalWidth, I.height / im.naturalHeight), w = im.naturalWidth * k, h = im.naturalHeight * k, [ox, oy] = getComputedStyle(im).objectPosition.split(' ').map(q => parseFloat(q) / 100), r = le.offsetWidth / 2;
    const ix = x - (I.left - L.left) - (I.width - w) * ox, iy = y - (I.top - L.top) - (I.height - h) * oy; le.style.setProperty('--x', x + 'px'); le.style.setProperty('--y', y + 'px'); le.style.backgroundSize = `${w * Z}px ${h * Z}px`; le.style.backgroundPosition = `${r - ix * Z}px ${r - iy * Z}px`; };
  const reposo = t => { const w = l.clientWidth, h = l.clientHeight, a = movil() ? [.50, .32] : [.57, .42]; return [w * a[0] + Math.sin(t * .5) * w * .06, h * a[1] + Math.cos(t * .37) * h * .10]; };
  const va = () => { le.style.backgroundImage = `url("${im.currentSrc}")`; [x, y] = reposo(0); pinta(); const f = ms => { const p = m || reposo(ms / 1000), k = m ? .25 : .04; x += (p[0] - x) * k; y += (p[1] - y) * k; pinta(); if (vis) requestAnimationFrame(f); }; if (!quieto) new IntersectionObserver(([q]) => { const antes = vis; vis = q.isIntersecting; if (vis && !antes) requestAnimationFrame(f); }).observe(l); };
  im.complete && im.naturalWidth ? va() : im.addEventListener('load', va, { once: true });
  const mv = e => { const r = l.getBoundingClientRect(); m = [e.clientX - r.left, e.clientY - r.top]; if (quieto) { [x, y] = m; pinta(); } }; l.parentElement.addEventListener('pointermove', mv); l.parentElement.addEventListener('pointerleave', () => { m = null; }); });

/* cada foto tiene su efecto: una vuelta en orden al llegar, y después al pasar el cursor */
const tactil = movil() || !matchMedia('(hover:hover) and (pointer:fine)').matches;
/* en pantallas táctiles no hay cursor: cada foto se anima al pasar por el centro, y otra vez si vuelves */
if (!quieto && tactil) { const o = new IntersectionObserver(L => L.filter(x => x.isIntersecting).forEach((x, i) => { const a = x.target; if (a.classList.contains('vivo')) return; setTimeout(() => { a.classList.add('vivo'); setTimeout(() => a.classList.remove('vivo'), 1600); }, i * 380); }), { rootMargin: '-18% 0px -26% 0px', threshold: .35 }); $$('.fotos .tarj').forEach(a => o.observe(a)); }
if (!quieto && !tactil) $$('.fotos').forEach(g => { let corre = 0; new IntersectionObserver(([x]) => { if (!x.isIntersecting || corre) return; corre = 1; const L = $$('.tarj', g).filter(a => a.offsetParent); let i = 0; const da = () => { L[i - 1]?.classList.remove('vivo'); if (i < L.length) { L[i++].classList.add('vivo'); setTimeout(da, 1500); } }; da(); }, { threshold: .2 }).observe(g); });
$$('[data-ve]').forEach(g => new IntersectionObserver(([x], o) => { if (x.isIntersecting) { g.classList.add('ve'); o.disconnect(); } }, { threshold: .35 }).observe(g));

/* tubos */
$$('[data-tubos]').forEach(s => { const T = $$('[role=tab]', s), P = $$('[role=tabpanel]', s), ve = i => { T.forEach((b, k) => { b.setAttribute('aria-selected', k === i); b.tabIndex = k === i ? 0 : -1; P[k].hidden = k !== i; }); }; T.forEach((b, i) => { b.onclick = () => ve(i); b.onkeydown = e => { const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (d) { const n = (i + d + T.length) % T.length; ve(n); T[n].focus(); } }; }); });

/* filtro del catálogo */
const cat = $('.catalogo'); if (cat) $$('[data-filtro]').forEach(b => b.onclick = () => { const f = b.dataset.filtro, ap = () => { $$('[data-filtro]').forEach(x => x.setAttribute('aria-pressed', x === b)); f === 'todo' ? delete cat.dataset.f : cat.dataset.f = f; $$('article', cat).forEach(a => a.hidden = f !== 'todo' && !a.dataset.zonas.split(' ').includes(f)); }; document.startViewTransition && !quieto ? document.startViewTransition(ap) : ap(); });

/* preparación */
const pr = $('[data-prep]'); if (pr) { pr.classList.add('js'); const L = $$('.prep-n a', pr), A = $$('article', pr); const ve = id => { if (!A.some(a => a.id === id)) id = A[0].id; A.forEach(a => a.classList.toggle('ve', a.id === id)); L.forEach(l => l.hash === '#' + id ? l.setAttribute('aria-current', 'true') : l.removeAttribute('aria-current')); };
  L.forEach(l => l.onclick = e => { e.preventDefault(); history.replaceState(null, '', l.hash); ve(l.hash.slice(1)); }); addEventListener('hashchange', () => ve(location.hash.slice(1))); ve(location.hash.slice(1));
  $$('[data-copia]', pr).forEach(b => { b.hidden = !navigator.clipboard; b.onclick = async () => { const a = b.closest('article'); try { await navigator.clipboard.writeText(`${$('h2', a).textContent}\n\n${$$('.checa span', a).map(s => '- ' + s.textContent).join('\n')}\n\nAvisar si:\n${$$('.simple li', a).map(s => '- ' + s.textContent).join('\n')}`); b.textContent = 'Lista copiada'; } catch { b.textContent = 'No se pudo copiar'; } setTimeout(() => b.textContent = 'Copiar esta lista', 2200); }; }); }

/* cita por WhatsApp: no guarda ni envía nada por su cuenta */
const f = $('.cita'); if (f) { const d = f.dia, loc = new Date(ahora - ahora.getTimezoneOffset() * 6e4); d.min = loc.toISOString().slice(0, 10);
  const mal = { nombre: () => !f.nombre.value.trim(), estudio: () => !f.estudio.value, dia: () => d.value && new Date(d.value + 'T12:00').getDay() === 0 };
  const rev = k => { const x = mal[k](), c = f[k]; c.setAttribute('aria-invalid', x); document.getElementById(c.getAttribute('aria-describedby')).hidden = !x; return x; };
  Object.keys(mal).forEach(k => f[k].addEventListener('change', () => rev(k)));
  f.onsubmit = e => { e.preventDefault(); const m = Object.keys(mal).filter(rev); if (m.length) return f[m[0]].focus();
    const dia = d.value ? ` el ${new Date(d.value + 'T12:00').toLocaleDateString('es-MX', { weekday: 'long', day: 'numeric', month: 'long' })}` : '', nota = f.nota.value.trim();
    open(`https://wa.me/${f.dataset.wa}?text=${encodeURIComponent(`Hola, soy ${f.nombre.value.trim()}. Quiero agendar: ${f.estudio.value}. Me acomoda${dia} ${f.hora.value}.${nota ? ' ' + nota : ''}`)}`, '_blank', 'noopener'); }; }

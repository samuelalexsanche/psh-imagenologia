// Motor del cuerpo por capas. WebGL2 puro, sin librerías.
// Capas: 0 piel, 1 hueso, 2 arterias, 3 venas, 4 tejido. "A" es lo que se ve bajo el haz y "B" sobre el haz.
import { MeshoptDecoder as Deco } from './meshopt_decoder.mjs';
// Anatomía: BodyParts3D, © The Database Center for Life Science, CC BY 4.0 (adaptada)
const VS = `#version 300 es
layout(location=0) in vec3 p; layout(location=1) in float l; layout(location=2) in vec4 n;
uniform mat4 VP; uniform mat3 R; uniform float cut, foco; uniform vec3 mira; uniform float ox, lat, resp;
out vec3 N, V, P; out float S; flat out int L, T;
void main(){
  P = p * 0.81917; L = int(l + .5); T = L >> 3; L = L & 7; // int16 normalizado -> unidades del modelo
  vec3 q = P;
  if (L == 2) q += n.xyz * lat * .010 * smoothstep(.10, .03, distance(P, vec3(.022, .115, .022)));
  q.z += resp * .006 * smoothstep(.17, .0, distance(P.xy, vec2(0., .12))) * step(0., P.z);
  q.y *= 1. + .20 * cut;
  float s = (P.y - foco) * 26.;
  q.z += cut * .13 * exp(-s * s);
  vec3 w = R * (q - vec3(0., mira.y * (1. + .20 * cut), 0.)); w.x -= mira.x;
  N = R * n.xyz; S = n.w; V = vec3(0., 0., mira.z) - w;
  gl_Position = VP * vec4(w, 1.); gl_Position.x += ox * gl_Position.w;
}`;
const FS = `#version 300 es
precision highp float;
in vec3 N, V, P; in float S; flat in int L, T;
uniform float A[5], B[5]; uniform float plano, cut, dens, t, pase, pulso, rayo; uniform vec3 lente;
out vec4 o;
float h(vec3 p){ return fract(sin(dot(floor(p), vec3(12.9898,78.233,37.719))) * 43758.5453); }
void main(){
  float k = lente.z > 0. ? 1. - smoothstep(lente.z - 2., lente.z, distance(gl_FragCoord.xy, lente.xy)) : step(plano, P.y);
  float a = mix(A[L], B[L], k);
  if (cut > .01 && fract(P.y * 34.) > 1. - .52 * cut) discard;
  a *= smoothstep(-.62, -.50, P.y);
  vec3 n = normalize(N), v = normalize(V); float d = abs(dot(n, v));
  if (pase < .5) { if (L == 0 || a < (L == 1 && rayo > .5 ? .02 : .6)) discard; o = vec4(0.); return; }
  if (a < .004) discard;
  float rim = pow(1. - d, 2.1);
  float luz = .5 + .5 * dot(n, normalize(vec3(-.45, .65, .7)));
  float haz = lente.z > 0. ? 0. : exp(-abs(P.y - plano) * 95.);
  vec3 c; float al;
  if (L == 0) {
    c = mix(vec3(.25,.72,1.), vec3(.86,.97,1.), rim) * (rim * 1.05 + .05 + haz * .5);
    o = vec4(c * a, rim * .10 * a); return;
  }
  if (L == 1 && rayo > .5) { // hueso: marfil frío con borde de luz, translúcido según la capa
    float som = mix(.30, 1., smoothstep(.05, .85, S)), lz = smoothstep(.16, 1.02, luz);
    vec3 q = mix(vec3(.16,.42,.66), vec3(.96,.975,.98), lz) * mix(vec3(.30,.52,.72), vec3(1.), som) + rim * vec3(.18,.42,.55);
    if (dens > 0.) { float z = smoothstep(.20,.05,abs(P.x)-.02) * smoothstep(-.01,-.05,P.y), m = .5 + .5 * sin(P.y * 58. + sin(P.x * 40.) * 1.4 + t * .8) * .8;
      vec3 k = m < .5 ? mix(vec3(1.,.16,.27), vec3(1.,.82,.22), m * 2.) : mix(vec3(1.,.82,.22), vec3(.10,.88,.80), m * 2. - 1.); q = mix(q, k * (.30 + .80 * lz) * mix(.55, 1., som) + rim * .25, dens * z); }
    float so = smoothstep(.55, .95, a), g = .16 + 1.05 * pow(1. - d, 1.3); // con otras capas encendidas se vuelve de vidrio
    vec4 vid = vec4(mix(vec3(.50,.82,1.), vec3(1.), g) * g * a * 1.15, .10 * a); o = mix(vid, vec4(q, 1.) * a, so) + vec4(vec3(haz * a * .5), 0.); return;
  }
  if (L == 4 && rayo > .5) {
    vec3 q = T == 1 ? vec3(1.,.77,.78) : T == 2 ? vec3(1.,.60,.64) : T == 3 ? vec3(.80,.25,.25) : T == 4 ? vec3(.96,.55,.46) : T == 5 ? vec3(1.,.70,.58) : T == 6 ? vec3(.86,.34,.36) : vec3(.80,.93,1.);
    float lz = smoothstep(.05, .95, luz); q = q * mix(vec3(.30,.32,.52), vec3(1.05), lz) * mix(vec3(.42,.40,.58), vec3(1.), smoothstep(.0, .7, S)) + rim * vec3(.30,.36,.42);
    float ap = a * (T == 2 ? mix(.55, .95, rim) : .94); o = vec4(q * ap + haz * a * .4, ap); return;
  }
  if (L == 1) {
    c = mix(vec3(.10,.36,.60), vec3(.97,.985,1.), smoothstep(.12, .92, luz)) + rim * vec3(.05,.16,.24);
    if (dens > 0.) { // mapa de densidad: columna baja y cadera
      float z = smoothstep(.20,.05,abs(P.x)-.02) * smoothstep(-.01,-.05,P.y);
      float m = .5 + .5 * sin(P.y * 58. + sin(P.x * 40.) * 1.4) * .7 + .15 * (h(P * 260.) - .5);
      vec3 q = m < .5 ? mix(vec3(.93,.16,.27), vec3(1.,.82,.22), m * 2.) : mix(vec3(1.,.82,.22), vec3(.10,.80,.78), m * 2. - 1.);
      c = mix(c, q * (.35 + .8 * luz), dens * z);
    }
  } else if (L == 2) {
    float w = pow(.5 + .5 * sin(length(P - vec3(.022,.115,.022)) * 26. - t * 5.2), 10.) * pulso;
    c = mix(vec3(.48,.02,.13), vec3(1.,.26,.32), luz) + w * vec3(.75,.35,.25) + rim * .18;
  } else if (L == 3) c = mix(vec3(.05,.16,.62), vec3(.36,.66,1.), luz) + rim * .2;
  else {
    c = mix(vec3(.13,.30,.52), vec3(.80,.90,.97), smoothstep(.2,.95,luz)) + rim * vec3(.1,.2,.28);
    if (P.y > .33) c = mix(c, vec3(1.,.80,.74) * (.30 + .8 * luz), .7);
    else if (P.y > -.075) c = mix(c, vec3(1.,.55,.56) * (.32 + .75 * luz), .55);
  }
  c *= mix(vec3(.16,.34,.52), vec3(1.), smoothstep(.0,.85,S));
  c += haz * vec3(.75,.95,1.);
  al = mix(a * (rim * .9 + .12), a, smoothstep(.25, .75, a));
  o = vec4(c * al, al);
}`;
const VA = `#version 300 es
layout(location=0) in vec2 a; uniform mat4 VP; uniform mat3 R; uniform vec3 mira; uniform float ox, y, cut; out vec2 q; out float z;
void main(){ float r = .415 + .012 * a.y; vec3 p = vec3(r * cos(a.x), y * (1. + .2 * cut) + a.y * .024 - mira.y * (1. + .2 * cut), r * sin(a.x)); vec3 w = R * p; w.x -= mira.x; q = a; z = w.z; gl_Position = VP * vec4(w, 1.); gl_Position.x += ox * gl_Position.w; }`;
const FA = `#version 300 es
precision highp float; in vec2 q; in float z; uniform float t, f; out vec4 o;
void main(){ float b = pow(abs(q.y), 7.); float c = exp(-q.y * q.y * 26.); float m = smoothstep(.86, .98, sin(q.x * 44.)) * smoothstep(.62, .4, abs(q.y));
  float g = pow(.5 + .5 * cos(q.x - t * 1.7), 26.) + pow(.5 + .5 * cos(q.x - t * 1.7 + 3.1416), 26.);
  float k = (.10 + .75 * b + .50 * c + .22 * m + 1.5 * g * (.35 + c)) * mix(.38, 1., smoothstep(-.4, .4, z)); o = vec4(mix(vec3(.30,.80,1.), vec3(1.), clamp(g + b * .6 + c * .3, 0., 1.)) * k * f, .12 * f * smoothstep(-.1, .3, z)); }`;
const persp = (f, asp, n, l) => { const s = 1 / Math.tan(f / 2); return [s / asp, 0, 0, 0, 0, s, 0, 0, 0, 0, (l + n) / (n - l), -1, 0, 0, 2 * l * n / (n - l), 0]; };
export const FOV = .46;

export async function crearCuerpo(lienzo, inicial, { movil = false, quieto = false, base = '' } = {}) {
  const gl = lienzo.getContext('webgl2', { antialias: true, alpha: true, premultipliedAlpha: true, preserveDrawingBuffer: false, powerPreference: 'high-performance' });
  if (!gl) return null;
  const r = await fetch(`${base}assets/3d/cuerpo${movil ? '-m' : ''}.bin?v=4`); if (!r.ok) return null;
  const buf = await r.arrayBuffer();
  const cab = new Uint32Array(buf, 0, 14), nv = cab[0], ni = cab[1], tramos = [0, 1, 2, 3, 4].map(i => [cab[2 + i * 2], cab[3 + i * 2]]);
  await Deco.ready; const vb = new Uint8Array(nv * 12), ib = new Uint8Array(ni * 4);
  Deco.decodeVertexBuffer(vb, nv, 12, new Uint8Array(buf, 56, cab[12])); Deco.decodeIndexBuffer(ib, ni, 4, new Uint8Array(buf, 56 + cab[12], cab[13]));
  const pg = gl.createProgram();
  for (const [t, s] of [[gl.VERTEX_SHADER, VS], [gl.FRAGMENT_SHADER, FS]]) { const x = gl.createShader(t); gl.shaderSource(x, s); gl.compileShader(x); if (!gl.getShaderParameter(x, gl.COMPILE_STATUS)) { console.error(gl.getShaderInfoLog(x)); return null; } gl.attachShader(pg, x); }
  gl.linkProgram(pg); gl.useProgram(pg);
  gl.bindVertexArray(gl.createVertexArray());
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, vb, gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 3, gl.SHORT, true, 12, 0);
  gl.enableVertexAttribArray(1); gl.vertexAttribPointer(1, 1, gl.SHORT, false, 12, 6);
  gl.enableVertexAttribArray(2); gl.vertexAttribPointer(2, 4, gl.BYTE, true, 12, 8);
  gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, ib, gl.STATIC_DRAW);
  const cuerpoVAO = gl.getParameter(gl.VERTEX_ARRAY_BINDING), pa = gl.createProgram();
  for (const [t, s] of [[gl.VERTEX_SHADER, VA], [gl.FRAGMENT_SHADER, FA]]) { const x = gl.createShader(t); gl.shaderSource(x, s); gl.compileShader(x); if (!gl.getShaderParameter(x, gl.COMPILE_STATUS)) console.error(gl.getShaderInfoLog(x)); gl.attachShader(pa, x); }
  gl.linkProgram(pa); const av = []; for (let i = 0; i <= 160; i++) av.push(i / 160 * 6.28319, -1, i / 160 * 6.28319, 1);
  const anilloVAO = gl.createVertexArray(); gl.bindVertexArray(anilloVAO); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(av), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0); gl.bindVertexArray(cuerpoVAO);
  const ua = {}; for (const k of ['VP', 'R', 'mira', 'ox', 'y', 'cut', 't', 'f']) ua[k] = gl.getUniformLocation(pa, k);
  const u = {}; for (const k of ['VP', 'R', 'cut', 'foco', 'mira', 'ox', 'A', 'B', 'plano', 'dens', 't', 'pase', 'lente', 'pulso', 'rayo', 'lat', 'resp']) u[k] = gl.getUniformLocation(pg, k);
  gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); gl.clearColor(0, 0, 0, 0);

  const api = { e: { ...inicial }, giro: 0, vel: 0, listo: false, antes: null, planoPx: 0 };
  let asp = 1, dpr = 1, cal = 1;
  const medir = () => { const b = lienzo.getBoundingClientRect(); if (!b.width) return; dpr = Math.min(devicePixelRatio || 1, movil ? 1.5 : 1.6) * cal; lienzo.width = b.width * dpr; lienzo.height = b.height * dpr; asp = b.width / b.height; };
  new ResizeObserver(() => { medir(); if (quieto) pintar(0); }).observe(lienzo); medir();
  // arrastre con inercia: solo horizontal, para no robar el scroll en el teléfono
  let x0 = null;
  lienzo.addEventListener('pointerdown', ev => { if (api.sinArrastre) return; x0 = ev.clientX; lienzo.setPointerCapture(ev.pointerId); });
  lienzo.addEventListener('pointermove', ev => { if (x0 === null) return; api.vel = (ev.clientX - x0) * .007; api.giro += api.vel; x0 = ev.clientX; if (quieto) pintar(0); });
  for (const f of ['pointerup', 'pointercancel']) lienzo.addEventListener(f, () => { x0 = null; });

  function pintar(ms) {
    const t = ms / 1000, e = api.e;
    if (api.antes) api.antes(t, api);
    if (x0 === null) { api.giro += api.vel; api.vel *= .94; if (!api.retener) api.giro *= .985; }
    const ry = (e.ry || 0) + api.giro + (quieto ? 0 : Math.sin(t * .45) * (e.vaiven ?? .22)), rx = e.rx || 0;
    const cy = Math.cos(ry), sy = Math.sin(ry), cx = Math.cos(rx), sx = Math.sin(rx);
    const R = [cy, sx * sy, -cx * sy, 0, cx, sx, sy, -sx * cy, cx * cy];
    const D = e.d || 2.8, M = persp(FOV, asp, .1, 10);
    // VP = proyección * traslación(0,0,-D)
    M[12] = M[8] * -D; M[13] = M[9] * -D; M[14] = M[10] * -D + M[14]; M[15] = -M[11] * D;
    gl.viewport(0, 0, lienzo.width, lienzo.height); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.uniformMatrix4fv(u.VP, false, M); gl.uniformMatrix3fv(u.R, false, R);
    const cut = e.cut || 0, fy = e.fy || 0, pl = e.plano ?? -2;
    gl.uniform1f(u.cut, cut); gl.uniform1f(u.foco, e.foco ?? 9); gl.uniform3f(u.mira, e.fx || 0, fy, D); gl.uniform1f(u.ox, e.ox || 0);
    gl.uniform1fv(u.A, e.A); gl.uniform1fv(u.B, e.B || e.A); gl.uniform1f(u.plano, pl); gl.uniform1f(u.dens, e.dens || 0); gl.uniform1f(u.t, t); gl.uniform1f(u.pulso, quieto ? 0 : e.pulso ?? 1);
    const f1 = (t * 1.12) % 1, lt = quieto ? 0 : Math.exp(-Math.pow((f1 - .12) * 13, 2)) + .55 * Math.exp(-Math.pow((f1 - .36) * 12, 2));
    gl.uniform1f(u.rayo, e.rayo || 0); gl.uniform1f(u.lat, lt); gl.uniform1f(u.resp, quieto ? 0 : Math.sin(t * 1.5));
    const L = e.lente; gl.uniform3f(u.lente, L ? L[0] * dpr : 0, L ? lienzo.height - L[1] * dpr : 0, L ? L[2] * dpr : 0);
    const capa = i => gl.drawElements(gl.TRIANGLES, tramos[i][1], gl.UNSIGNED_INT, tramos[i][0] * 4);
    const usa = i => e.A[i] > .003 || (e.B && e.B[i] > .003);
    gl.enable(gl.DEPTH_TEST); gl.depthFunc(gl.LEQUAL); gl.depthMask(true); gl.colorMask(false, false, false, false); gl.uniform1f(u.pase, 0);
    for (let i = e.rayo ? 2 : 1; i < 5; i++) if (usa(i)) capa(i);
    gl.colorMask(true, true, true, true); gl.depthMask(false); gl.uniform1f(u.pase, 1);
    for (const i of e.rayo ? [4, 3, 2] : [4, 3, 2, 1]) if (usa(i)) capa(i);
    if (e.rayo && usa(1)) { // el hueso va al final y con su propia profundidad: deja ver lo de atrás sin encimarse consigo mismo
      gl.colorMask(false, false, false, false); gl.depthMask(true); gl.uniform1f(u.pase, 0); capa(1); gl.colorMask(true, true, true, true); gl.depthMask(false); gl.uniform1f(u.pase, 1); capa(1);
    }
    gl.disable(gl.DEPTH_TEST); if (usa(0)) capa(0);
    if (e.anillo > .01) {
      gl.enable(gl.DEPTH_TEST); gl.useProgram(pa); gl.bindVertexArray(anilloVAO);
      gl.uniformMatrix4fv(ua.VP, false, M); gl.uniformMatrix3fv(ua.R, false, R); gl.uniform3f(ua.mira, e.fx || 0, fy, D); gl.uniform1f(ua.ox, e.ox || 0); gl.uniform1f(ua.y, pl); gl.uniform1f(ua.cut, cut); gl.uniform1f(ua.t, quieto ? 0 : t); gl.uniform1f(ua.f, e.anillo);
      gl.drawArrays(gl.TRIANGLE_STRIP, 0, 322); gl.useProgram(pg); gl.bindVertexArray(cuerpoVAO);
    }
    const f = 1 / Math.tan(FOV / 2); api.planoPx = (.5 - .5 * f * (pl - fy) * (1 + .2 * cut) * cx / D) * lienzo.height / dpr;
    if (api.despues) api.despues(api);
    if (!api.listo) { api.listo = true; lienzo.classList.add('listo'); }
  }
  api.pintar = pintar;
  let vis = false, id = 0; let ant = 0, lentos = 0, cuadros = 0;
  // si el equipo va lento, baja la resolución del 3D en vez de trabarse
  const ciclo = ms => { const dt = ms - ant; ant = ms; if (dt < 200) { cuadros++; if (dt > 26) lentos++; if (cuadros === 45) { if (lentos > 24 && cal > .55) { cal *= .8; medir(); } cuadros = lentos = 0; } }
    pintar(ms); id = vis && !document.hidden ? requestAnimationFrame(ciclo) : 0; };
  const arranca = () => { if (vis && !id && !document.hidden) id = requestAnimationFrame(ciclo); };
  new IntersectionObserver(([x]) => { vis = x.isIntersecting; arranca(); }).observe(lienzo);
  document.addEventListener('visibilitychange', arranca);
  return api;
}

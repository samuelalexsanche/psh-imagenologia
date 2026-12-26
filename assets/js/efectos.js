// Efectos propios de algunos estudios: ultrasonido, hueso poroso y células. WebGL2 sin librerías.
function programa(gl, vs, fs) {
  const p = gl.createProgram();
  for (const [t, s] of [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, fs]]) { const x = gl.createShader(t); gl.shaderSource(x, '#version 300 es\nprecision highp float;\n' + s); gl.compileShader(x); if (!gl.getShaderParameter(x, gl.COMPILE_STATUS)) { console.error(gl.getShaderInfoLog(x)); return null; } gl.attachShader(p, x); }
  gl.linkProgram(p); return p;
}
function bucle(c, quieto, pinta) {
  let vis = false, id = 0;
  const medir = () => { const b = c.getBoundingClientRect(), d = Math.min(devicePixelRatio || 1, 1.5); if (b.width) { c.width = b.width * d; c.height = b.height * d; } };
  const f = ms => { pinta(ms / 1000); c.classList.add('listo'); id = vis && !document.hidden && !quieto ? requestAnimationFrame(f) : 0; };
  new ResizeObserver(() => { medir(); if (quieto) f(4000); }).observe(c); medir();
  const va = () => { if (vis && !id) id = requestAnimationFrame(f); };
  new IntersectionObserver(([x]) => { vis = x.isIntersecting; va(); }).observe(c); document.addEventListener('visibilitychange', va);
  return () => { if (quieto) f(4000); };
}
const RUIDO = `
float h(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); }
float n(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y); }
float fb(vec2 p){ return n(p)*.5+n(p*2.1+7.)*.3+n(p*4.3+3.)*.2; }`;
const PLANO = 'layout(location=0) in vec2 a; out vec2 uv; void main(){ uv=a; gl_Position=vec4(a,0.,1.); }';
function pantalla(c, fs, uniformes, quieto) {
  const gl = c.getContext('webgl2', { alpha: true, premultipliedAlpha: true }); if (!gl) return null;
  const p = programa(gl, PLANO, fs); if (!p) return null; gl.useProgram(p);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
  const L = k => gl.getUniformLocation(p, k), ur = L('res'), ut = L('t'), us = Object.keys(uniformes).map(k => [k, L(k)]);
  return bucle(c, quieto, t => { gl.viewport(0, 0, c.width, c.height); gl.uniform2f(ur, c.width, c.height); gl.uniform1f(ut, t); for (const [k, l] of us) gl.uniform1f(l, uniformes[k]); gl.drawArrays(gl.TRIANGLES, 0, 3); });
}

export function ultrasonido(c, quieto) {
  const u = { sonda: 0 }; let meta = 0;
  const FS = RUIDO + `
in vec2 uv; uniform vec2 res; uniform float t, sonda; out vec4 o;
float el(vec2 p, vec2 c, vec2 r, float a){ p-=c; p=mat2(cos(a),-sin(a),sin(a),cos(a))*p; return length(p/r)-1.; }
void main(){
  vec2 p = uv; p.x *= res.x/res.y; p = vec2(p.x, .98 - p.y); // origen arriba
  float ap=.34; vec2 q = p + vec2(0., ap); float r=length(q)-ap, an=atan(q.x,q.y);
  float abre=.50, borde = smoothstep(abre, abre-.012, abs(an))*smoothstep(0.,.012,r)*smoothstep(1.86,1.84,r);
  float res1 = sin(t*1.3)*.022;
  vec2 b = vec2(q.x + sonda*.55, r + res1);
  b += (vec2(fb(b*4.), fb(b*4.+9.))-.5)*.05;
  float e = .30 + .22*fb(b*vec2(5.,7.));
  float hig = el(b, vec2(-.10,.62), vec2(.85,.50), .1); e = mix(e, .40+.12*fb(b*11.), smoothstep(.05,-.05,hig));
  float ri = el(b, vec2(.22,1.02), vec2(.46,.23), -.32); e = mix(e, .20+.10*fb(b*14.), smoothstep(.05,-.06,ri)); e += .55*exp(-abs(ri)*22.);
  float ce = el(b, vec2(.22,1.02), vec2(.27,.09), -.32); e = mix(e, .82, smoothstep(.35,-.5,ce));
  for(int i=0;i<4;i++){ float k=float(i); float v=el(b, vec2(-.45+k*.21,.50+.13*sin(k*2.4)), vec2(.075,.026), .5-k*.45); e=mix(e,.05,smoothstep(.15,-.1,v)); e+=.22*exp(-abs(v)*9.); }
  float dia = abs(length(b-vec2(-.05,.35))-1.22); e += .75*exp(-dia*48.)*smoothstep(-.6,.1,b.x+.5);
  e += .35*exp(-r*16.);
  float gr = h(vec2(floor((an+sonda*.35)*210.), floor(r*230.)) + floor(t*14.)*.013), g2=n(vec2((an+sonda*.35)*95., r*150.));
  e *= .34 + 1.0*g2*(.55+.6*gr); e *= mix(1.12,.55,r/1.86);
  float barre = exp(-abs(an - (fract(t*.55)*2.-1.)*abre)*26.)*.16;
  vec3 col = mix(vec3(.01,.05,.10), vec3(.86,.96,1.), pow(clamp(e,0.,1.),1.12)) + barre*vec3(.2,.75,1.);
  o = vec4(col*borde, borde);
}`;
  const re = pantalla(c, FS, u, quieto); if (!re) return;
  c.addEventListener('pointermove', e => { const b = c.getBoundingClientRect(); meta = ((e.clientX - b.left) / b.width - .5) * 1.5; if (quieto) { u.sonda = meta; re(); } });
  c.addEventListener('pointerleave', () => { meta = 0; });
  const auto = () => { u.sonda += (meta - u.sonda) * .07; requestAnimationFrame(auto); }; if (!quieto) auto();
  return v => { meta = v; if (quieto) { u.sonda = v; re(); } };
}

export function hueso(c, quieto) {
  const u = { d: .8 };
  const FS = RUIDO + `
in vec2 uv; uniform vec2 res; uniform float t, d; out vec4 o;
float celda(vec2 p, float w){ vec2 i=floor(p),f=fract(p); float a=9.,b=9.; for(int y=-1;y<2;y++)for(int x=-1;x<2;x++){ vec2 g=vec2(x,y); vec2 k=g+.5+.42*sin(vec2(h(i+g),h(i+g+31.))*6.28)-f; float l=dot(k,k); if(l<a){b=a;a=l;}else if(l<b)b=l; } return sqrt(b)-sqrt(a); }
void main(){
  vec2 p=uv*vec2(res.x/res.y,1.); vec3 col=vec3(.012,.10,.20);
  for(int i=3;i>=0;i--){ // capas de trabéculas con profundidad
    float k=float(i); vec2 q=p*(2.7+k*.75)+vec2(k*3.7+sin(t*.12)*.12/(1.+k), k*1.9+t*.012*(1.+k)); q+=(vec2(n(q*1.3),n(q*1.3+5.))-.5)*.55;
    float g=mix(.045,.36,d)*(.65+.7*n(q*.8+k)); float e=celda(q,g); float rompe=smoothstep(d*1.15+.05,d*1.15-.25,n(q*1.1+20.)); g*=1.-.85*rompe*(1.-d);
    float m=smoothstep(g,g*.62,e); float luz=.62+.5*smoothstep(g,0.,e)-.25*k*.55;
    col=mix(col, mix(vec3(.12,.42,.62),vec3(.98,.97,.92),clamp(luz,0.,1.)), m*(1.-k*.17)); if(i>0) col*=.93; }
  o=vec4(col,1.);
}`;
  const re = pantalla(c, FS, u, quieto); if (!re) return;
  return v => { u.d = v; re(); };
}

export function celulas(c, quieto) {
  const gl = c.getContext('webgl2', { alpha: true, premultipliedAlpha: true, antialias: true }); if (!gl) return;
  const p = programa(gl, `
layout(location=0) in vec2 a; layout(location=1) in vec4 i; layout(location=2) in vec4 g; uniform float t, asp; out vec3 N; out float Z; out vec3 W;
vec3 sup(vec2 a){ float s=sin(a.y), c=cos(a.y); float r=abs(s); float e=.30*(.42+1.25*r*r-.95*r*r*r*r)*sign(c)*sqrt(max(0.,1.-r*r))*1.6; return vec3(r*cos(a.x), e, r*sin(a.x)); }
mat3 gi(vec3 e, float w){ e=normalize(e); float s=sin(w),c=cos(w),k=1.-c; return mat3(k*e.x*e.x+c,k*e.x*e.y+e.z*s,k*e.x*e.z-e.y*s,k*e.x*e.y-e.z*s,k*e.y*e.y+c,k*e.y*e.z+e.x*s,k*e.x*e.z+e.y*s,k*e.y*e.z-e.x*s,k*e.z*e.z+c); }
void main(){
  vec3 q=sup(a), u=sup(a+vec2(.02,0.))-q, v=sup(vec2(a.x,min(a.y+.02,3.12)))-q; vec3 no=cross(v,u); no=length(no)>1e-9?normalize(no):vec3(0.,1.,0.); no=mix(vec3(0.,cos(a.y)>0.?1.:-1.,0.)*(dot(no,vec3(0.,cos(a.y),0.))<0.?-1.:1.),no,smoothstep(.12,.5,abs(sin(a.y))));
  mat3 R=gi(g.xyz, g.w+t*(.25+.35*fract(g.w)));
  float x=mod(i.x+t*i.w,1.)*2.-1.; vec3 c=vec3(x*4.6, i.y*2.1+.14*sin(t*.6+g.w*3.), -i.z*5.);
  vec3 w=R*q*.40+c; N=R*no; W=w; Z=-w.z; float d=4.2-w.z; gl_Position=vec4(w.x*2.35/asp, w.y*2.35, (d-1.)*.1*d-.0, d); gl_Position.z=(d/12.-.5)*2.*d;
}`, `
in vec3 N; in float Z; in vec3 W; out vec4 o; void main(){ vec3 n=normalize(N), v=normalize(vec3(0.,0.,4.2)-W); if(dot(n,v)<0.) n=-n; float l=.5+.5*dot(n,normalize(vec3(-.4,.8,.6))), r=pow(1.-abs(dot(n,v)),2.4), s=pow(max(0.,dot(n,normalize(v+vec3(-.4,.8,.6)))),42.);
  vec3 c=mix(vec3(.36,.0,.07),vec3(.94,.10,.20),l)+r*vec3(.55,.24,.30)+s*.35; float f=smoothstep(.6,5.2,Z); c=mix(c,vec3(.0,.40,.66),f*.80); o=vec4(c,1.); }`);
  if (!p) return; gl.useProgram(p);
  const U = 26, H = 14, v = [], ix = []; for (let y = 0; y <= H; y++) for (let x = 0; x <= U; x++) v.push(x / U * 6.2832, y / H * 3.1416);
  for (let y = 0; y < H; y++) for (let x = 0; x < U; x++) { const a = y * (U + 1) + x; ix.push(a, a + 1, a + U + 1, a + 1, a + U + 2, a + U + 1); }
  const N = innerWidth < 760 ? 60 : 110, I = []; let s = 7; const z = () => (s = s * 16807 % 2147483647) / 2147483647;
  for (let k = 0; k < N; k++) { const pr = z(); I.push(z(), z() * 2 - 1, pr, .012 + .016 * (1 - pr) + .006 * z(), z() - .5, z() - .5, z() - .5, z() * 6.28); }
  const b = (t, d) => { gl.bindBuffer(t, gl.createBuffer()); gl.bufferData(t, d, gl.STATIC_DRAW); };
  b(gl.ARRAY_BUFFER, new Float32Array(v)); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
  b(gl.ARRAY_BUFFER, new Float32Array(I)); for (const k of [1, 2]) { gl.enableVertexAttribArray(k); gl.vertexAttribPointer(k, 4, gl.FLOAT, false, 32, (k - 1) * 16); gl.vertexAttribDivisor(k, 1); }
  b(gl.ELEMENT_ARRAY_BUFFER, new Uint16Array(ix)); gl.enable(gl.DEPTH_TEST); const ut = gl.getUniformLocation(p, 't'), ua = gl.getUniformLocation(p, 'asp');
  bucle(c, quieto, t => { gl.viewport(0, 0, c.width, c.height); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); gl.uniform1f(ut, t); gl.uniform1f(ua, c.width / c.height); gl.drawElementsInstanced(gl.TRIANGLES, ix.length, gl.UNSIGNED_SHORT, 0, N); });
}

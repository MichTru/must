/* MUST — fumo nelle testate. WebGL a bassa risoluzione, si ferma fuori schermo,
   un solo fotogramma fisso con "riduci movimento". Senza WebGL resta lo sfondo CSS. */
(() => {
  "use strict";
  const FRAG = `
precision mediump float;
uniform vec2 uRes; uniform float uTime; uniform vec2 uPtr; uniform float uSoft;
float hash(vec2 p){ p = fract(p*vec2(123.34,456.21)); p += dot(p,p+45.32); return fract(p.x*p.y); }
float noise(vec2 p){ vec2 i=floor(p), f=fract(p); vec2 u=f*f*(3.-2.*f);
  return mix(mix(hash(i),hash(i+vec2(1,0)),u.x), mix(hash(i+vec2(0,1)),hash(i+vec2(1,1)),u.x), u.y); }
float fbm(vec2 p){ float v=0., a=.5; mat2 m=mat2(1.6,1.2,-1.2,1.6); for(int i=0;i<5;i++){ v+=a*noise(p); p=m*p; a*=.5; } return v; }
void main(){
  vec2 uv = gl_FragCoord.xy / uRes; vec2 p = uv * vec2(uRes.x/uRes.y, 1.) * 1.6;
  float t = uTime * .045;
  vec2 d = uv - uPtr; float pull = exp(-dot(d,d)*9.) * .35;
  vec2 q = vec2(fbm(p + vec2(0., -t*1.6)), fbm(p + vec2(5.2, 1.3) - t));
  vec2 r = vec2(fbm(p + 3.5*q + vec2(1.7, 9.2) + t*.6 + pull), fbm(p + 3.5*q + vec2(8.3, 2.8) - t*.4));
  float f = fbm(p + 3.*r);
  float wisps = smoothstep(.38, .92, f) * (.55 + .45*length(q));
  float side = smoothstep(.05, .85, uv.x) * smoothstep(-.1, .55, uv.y + uv.x*.25);
  float a = wisps * side * mix(1.0, .5, uSoft);
  gl_FragColor = vec4(vec3(1.), a);
}`;
  const VERT = "attribute vec2 p; void main(){ gl_Position = vec4(p,0.,1.); }";

  document.querySelectorAll("[data-smoke]").forEach((canvas) => {
    const gl = canvas.getContext("webgl", { premultipliedAlpha: false, antialias: false, alpha: true });
    if (!gl) return;
    const sh = (type, src) => { const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); return gl.getShaderParameter(s, gl.COMPILE_STATUS) ? s : null; };
    const vs = sh(gl.VERTEX_SHADER, VERT), fs = sh(gl.FRAGMENT_SHADER, FRAG);
    if (!vs || !fs) return;
    const prog = gl.createProgram(); gl.attachShader(prog, vs); gl.attachShader(prog, fs); gl.linkProgram(prog);
    if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) return;
    gl.useProgram(prog);
    const buf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf);
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    const loc = gl.getAttribLocation(prog, "p"); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
    gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);
    const u = (n) => gl.getUniformLocation(prog, n);
    const uRes = u("uRes"), uTime = u("uTime"), uPtr = u("uPtr"), uSoft = u("uSoft");
    gl.uniform1f(uSoft, canvas.hasAttribute("data-smoke-soft") ? 1 : 0);

    const still = matchMedia("(prefers-reduced-motion: reduce)").matches;
    const ptr = { x: .7, y: .6, tx: .7, ty: .6 };
    let visible = true, raf = 0, t0 = performance.now();

    const resize = () => {
      const scale = Math.min(window.devicePixelRatio || 1, 2) * 0.5; // mezza risoluzione: il fumo è morbido
      const w = Math.max(1, Math.round(canvas.clientWidth * scale)), h = Math.max(1, Math.round(canvas.clientHeight * scale));
      if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; gl.viewport(0, 0, w, h); }
      gl.uniform2f(uRes, w, h);
    };
    const draw = (now) => {
      ptr.x += (ptr.tx - ptr.x) * .04; ptr.y += (ptr.ty - ptr.y) * .04;
      gl.uniform1f(uTime, still ? 40 : (now - t0) / 1000 + 40);
      gl.uniform2f(uPtr, ptr.x, ptr.y);
      gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT);
      gl.drawArrays(gl.TRIANGLES, 0, 3);
    };
    const loop = (now) => { draw(now); raf = visible && !document.hidden ? requestAnimationFrame(loop) : 0; };
    const start = () => { if (!raf && !still) raf = requestAnimationFrame(loop); };

    resize(); draw(performance.now()); canvas.setAttribute("data-ready", "");
    new ResizeObserver(() => { resize(); if (still) draw(performance.now()); }).observe(canvas);
    if (still) return;
    new IntersectionObserver(([e]) => { visible = e.isIntersecting; if (visible) start(); }).observe(canvas);
    document.addEventListener("visibilitychange", () => { if (!document.hidden) start(); });
    canvas.parentElement.addEventListener("pointermove", (e) => {
      const r = canvas.getBoundingClientRect();
      ptr.tx = (e.clientX - r.left) / r.width; ptr.ty = 1 - (e.clientY - r.top) / r.height;
    }, { passive: true });
    start();
  });
})();

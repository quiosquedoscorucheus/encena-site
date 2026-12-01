/* encena. — camada de movimento partilhada (opções F e H).
   Tudo respeita "reduzir movimento" e nada depende do rato: no telemóvel funciona ao toque. */
(() => {
  const calmo = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const rato = matchMedia("(hover: hover) and (pointer: fine)").matches;
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const ease = (t) => (t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
  const M = (window.encena = window.encena || {});
  const onFrame = []; M.onFrame = (f) => onFrame.push(f);

  /* 1. Scroll suave (só com rato; no telemóvel o scroll nativo já é suave) */
  let lenis = null;
  if (!calmo && rato && window.Lenis) {
    lenis = new Lenis({ lerp: 0.09, anchors: { offset: -80 } });
    document.documentElement.classList.add("lenis");
  }
  M.lenis = lenis;

  /* 2. Títulos palavra a palavra */
  const split = (el) => {
    let i = 0;
    const walk = (node) => {
      [...node.childNodes].forEach((n) => {
        if (n.nodeType === 3) {
          const frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach((w) => {
            if (!w) return;
            if (/^\s+$/.test(w)) { frag.appendChild(document.createTextNode(w)); return; }
            const o = document.createElement("span"); o.className = "sw"; o.setAttribute("aria-hidden", "true");
            const s = document.createElement("span"); s.textContent = w; s.style.setProperty("--i", i++);
            o.appendChild(s); frag.appendChild(o);
          });
          n.replaceWith(frag);
        } else if (n.nodeType === 1 && n.tagName !== "BR") walk(n);
      });
    };
    el.setAttribute("aria-label", el.textContent.replace(/\s+/g, " ").trim());
    walk(el);
  };
  document.querySelectorAll("[data-split]").forEach(split);

  /* 3. Frase que se pinta com o scroll */
  const fills = [...document.querySelectorAll("[data-fill]")].map((el) => {
    const words = [];
    el.setAttribute("aria-label", el.textContent.replace(/\s+/g, " ").trim());
    const walk = (node) => [...node.childNodes].forEach((n) => {
      if (n.nodeType === 3) {
        const frag = document.createDocumentFragment();
        n.textContent.split(/(\s+)/).forEach((w) => {
          if (!w) return;
          if (/^\s+$/.test(w)) return frag.appendChild(document.createTextNode(w));
          const s = document.createElement("span"); s.className = "fw"; s.textContent = w; s.setAttribute("aria-hidden", "true");
          words.push(s); frag.appendChild(s);
        });
        n.replaceWith(frag);
      } else if (n.nodeType === 1) walk(n);
    });
    walk(el);
    if (calmo) words.forEach((w) => w.classList.add("on"));
    return { el, words };
  });

  /* 4. Entradas: títulos, imagens que abrem, blocos */
  const io = new IntersectionObserver((es) => es.forEach((e) => {
    if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
  }), { threshold: 0.2, rootMargin: "0px 0px -8% 0px" });
  document.querySelectorAll("[data-split],[data-reveal],.reveal").forEach((el) => (calmo ? el.classList.add("in") : io.observe(el)));

  /* 5. Interpolação por linhas (inspirada nas "Interpolations" da Hebbia) */
  const loadImg = (src) => new Promise((r) => { const i = new Image(); i.decoding = "async"; i.onload = () => r(i); i.src = src; });
  M.interp = (canvas) => {
    const ctx = canvas.getContext("2d");
    let W = 0, H = 0, dpr = 1;
    const fit = () => {
      const r = canvas.getBoundingClientRect(); dpr = Math.min(2, devicePixelRatio || 1);
      W = Math.round(r.width * dpr); H = Math.round(r.height * dpr);
      if (canvas.width !== W || canvas.height !== H) { canvas.width = W; canvas.height = H; }
    };
    // recorte "cover" de uma imagem para o tamanho do canvas
    const cover = (img) => {
      const s = Math.max(W / img.naturalWidth, H / img.naturalHeight);
      const w = W / s, h = H / s;
      return { sx: (img.naturalWidth - w) / 2, sy: (img.naturalHeight - h) / 2, sw: w, sh: h, k: 1 / s };
    };
    const noise = (i) => (Math.sin(i * 0.173) * 0.5 + Math.sin(i * 0.047 + 1.3) * 0.35 + Math.sin(i * 0.91) * 0.15 + 1) / 2;
    const draw = (A, B, t) => {
      if (!A || !W) return;
      const a = cover(A);
      ctx.drawImage(A, a.sx, a.sy, a.sw, a.sh, 0, 0, W, H);
      if (!B || t <= 0) return;
      const b = cover(B);
      if (t >= 1) { ctx.drawImage(B, b.sx, b.sy, b.sw, b.sh, 0, 0, W, H); return; }
      const col = Math.max(3, Math.round(5 * dpr)), N = Math.ceil(W / col);
      // escurece ligeiramente a imagem antiga enquanto a nova entra
      ctx.fillStyle = `rgba(10,10,10,${0.35 * Math.sin(Math.PI * t)})`; ctx.fillRect(0, 0, W, H);
      for (let i = 0; i < N; i++) {
        const lt = clamp(t * 1.7 - noise(i) * 0.7);
        if (lt <= 0) continue;
        const e = ease(lt), x = i * col, w = Math.max(1, col * e);
        const dy = (1 - e) * (noise(i * 3.1) - 0.5) * H * 0.18;
        ctx.globalAlpha = 0.35 + 0.65 * e;
        ctx.drawImage(B, b.sx + x * b.k, b.sy, w * b.k, b.sh, x + (col - w) / 2, dy, w, H);
      }
      ctx.globalAlpha = 1;
    };
    return { fit, draw, loadImg };
  };

  /* 6. Cursor próprio e botões magnéticos (só com rato) */
  if (rato && !calmo) {
    const cur = document.createElement("div"); cur.className = "cur"; cur.innerHTML = "<span></span>";
    document.body.appendChild(cur); document.documentElement.classList.add("has-cur");
    const lab = cur.firstChild;
    let x = innerWidth / 2, y = innerHeight / 2, cx = x, cy = y;
    addEventListener("pointermove", (e) => {
      x = e.clientX; y = e.clientY; cur.classList.add("on");
      const t = e.target.closest && e.target.closest("[data-cursor]");
      if (t) { lab.textContent = t.dataset.cursor; cur.classList.add("big"); } else cur.classList.remove("big");
    }, { passive: true });
    document.addEventListener("pointerleave", () => cur.classList.remove("on"));
    onFrame.push(() => { cx += (x - cx) * 0.22; cy += (y - cy) * 0.22; cur.style.transform = `translate(${cx}px,${cy}px)`; });

    document.querySelectorAll(".btn").forEach((b) => {
      b.addEventListener("pointermove", (e) => {
        const r = b.getBoundingClientRect();
        b.style.transform = `translate(${(e.clientX - r.left - r.width / 2) * 0.22}px,${(e.clientY - r.top - r.height / 2) * 0.3}px)`;
      });
      b.addEventListener("pointerleave", () => { b.style.transform = ""; });
      b.style.transition = "transform .45s cubic-bezier(.2,.7,.2,1), background .2s, color .2s";
    });
  }

  /* 7. Transição suave para a página de envio */
  const pt = document.createElement("div"); pt.className = "pt"; pt.textContent = "encena."; document.body.appendChild(pt);
  document.addEventListener("click", (e) => {
    const a = e.target.closest("a[href]");
    if (!a || calmo || e.metaKey || e.ctrlKey || e.shiftKey || a.target === "_blank") return;
    const u = new URL(a.href, location.href);
    if (u.origin !== location.origin || u.pathname === location.pathname) return;
    e.preventDefault(); pt.classList.add("go"); setTimeout(() => (location.href = u.href), 520);
  });
  addEventListener("pageshow", () => pt.classList.remove("go"));

  /* 8. Um só ciclo de animação para tudo o que depende do scroll */
  const track = [...document.querySelectorAll("[data-track]")];
  let lastY = -1;
  const frame = (t) => {
    if (lenis) lenis.raf(t);
    const y = scrollY, vh = innerHeight;
    if (y !== lastY) {
      document.body.classList.toggle("scrolled", y > 60);
      fills.forEach(({ el, words }) => {
        if (calmo) return;
        const r = el.getBoundingClientRect();
        const p = clamp((vh * 0.85 - r.top) / (r.height + vh * 0.35));
        const n = Math.round(p * words.length);
        words.forEach((w, i) => w.classList.toggle("on", i < n));
      });
      track.forEach((el) => {
        const r = el.getBoundingClientRect();
        el.style.setProperty("--p", clamp((vh * 0.8 - r.top) / (vh * 0.6)).toFixed(3));
      });
      lastY = y;
    }
    onFrame.forEach((f) => f(t, y, vh));
    requestAnimationFrame(frame);
  };
  requestAnimationFrame(frame);
})();

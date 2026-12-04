/* =========================================================
   CONFIGURACIÓN DE GOOGLE ADSENSE
   Cambia este valor por tu ID de editor (lo ves en AdSense,
   Cuenta > Información de la cuenta). Ejemplo: ca-pub-1234567890123456
   Mientras quede el de ejemplo, se muestran recuadros grises.
   ========================================================= */
var ADSENSE_CLIENT = 'ca-pub-XXXXXXXXXXXXXXXX';

{
  /* Anuncios */
  const ok = /^ca-pub-\d{16}$/.test(ADSENSE_CLIENT);
  if (ok) {
    const s = document.createElement('script');
    s.async = true;
    s.crossOrigin = 'anonymous';
    s.src = 'https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=' + ADSENSE_CLIENT;
    document.head.appendChild(s);
    window.adsbygoogle = window.adsbygoogle || [];
    for (const box of document.querySelectorAll('.ad')) {
      /* Sin ID de bloque real: se usan los anuncios automáticos y se oculta el hueco */
      if (!/^\d{10}$/.test(box.dataset.slot || '') || /^0+$/.test(box.dataset.slot)) { box.style.display = 'none'; continue; }
      const ins = document.createElement('ins');
      ins.className = 'adsbygoogle';
      ins.style.display = 'block';
      ins.dataset.adClient = ADSENSE_CLIENT;
      ins.dataset.adSlot = box.dataset.slot;
      ins.dataset.adFormat = box.dataset.format || 'auto';
      if (box.dataset.layout) ins.dataset.adLayout = box.dataset.layout;
      ins.dataset.fullWidthResponsive = 'true';
      box.appendChild(ins);
      box.classList.add('live');
      try { window.adsbygoogle.push({}); } catch (e) {}
    }
  }

  /* Fecha de hoy en la cabecera */
  const d = document.getElementById('today');
  if (d) {
    try {
      const t = new Date().toLocaleDateString('es-ES', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' });
      d.textContent = t.charAt(0).toUpperCase() + t.slice(1);
    } catch (e) {}
  }

  /* Sismograma ilustrativo (página del sismo) */
  const svg = document.getElementById('seis');
  if (svg) {
    const draw = () => {
      const W = svg.clientWidth, H = svg.clientHeight;
      if (!W || !H) return;
      const mid = H / 2, peak = W * 0.42, step = W < 520 ? 40 : 60;
      let g = '';
      for (let x = 0; x <= W; x += step) g += `<line x1="${x}" y1="0" x2="${x}" y2="${H}" stroke="var(--grid)"/>`;
      for (let y = mid % 30; y <= H; y += 30) g += `<line x1="0" y1="${y}" x2="${W}" y2="${y}" stroke="var(--grid)"/>`;
      let seed = 7;
      const rnd = () => (seed = (seed * 9301 + 49297) % 233280) / 233280;
      let p = `M0 ${mid}`;
      for (let x = 0; x <= W; x += 2) {
        const k = (x - peak) / (W * 0.08);
        let a = x < peak ? 2 + 40 * Math.exp(-(k ** 2) * 2) : 4 + H * 0.44 * Math.exp(-Math.abs(k) * 0.55);
        if (x < peak - W * 0.12) a = 2 + rnd() * 3;
        const y = mid + (rnd() * 2 - 1) * a * Math.sin(x * 0.9);
        p += ` L${x} ${Math.max(4, Math.min(H - 4, y)).toFixed(1)}`;
      }
      const lx = Math.min(peak + 12, W - 140);
      svg.innerHTML = g +
        `<line x1="0" y1="${mid}" x2="${W}" y2="${mid}" stroke="var(--line)"/>` +
        `<path class="trace" d="${p}" fill="none" stroke="var(--red)" stroke-width="1.4" stroke-linejoin="round"/>` +
        `<line x1="${peak}" y1="8" x2="${peak}" y2="${H - 8}" stroke="var(--ink)" stroke-dasharray="3 4"/>` +
        `<text x="${lx}" y="24" font-family="Archivo,sans-serif" font-size="13" font-weight="600" fill="var(--ink)">07:36 · M 6,8</text>`;
      const tr = svg.querySelector('.trace');
      tr.style.setProperty('--len', Math.ceil(tr.getTotalLength()));
    };
    const ro = new ResizeObserver(draw);
    ro.observe(svg);
  }
}

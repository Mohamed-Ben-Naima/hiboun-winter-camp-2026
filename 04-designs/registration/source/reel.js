// Registration Reel timeline. seek(t) draws the frame at time t (seconds); it returns once the
// footage frame has been decoded, so a screenshot taken right after is complete.
(function () {
  const R = window.REEL;
  const $ = id => document.getElementById(id);
  const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
  const lerp = (a, b, p) => a + (b - a) * p;
  const P = (t, a, b) => clamp((t - a) / (b - a));
  const eo = p => 1 - Math.pow(1 - p, 3);
  const eback = p => { const c1 = 1.9, c3 = c1 + 1; return 1 + c3 * Math.pow(p - 1, 3) + c1 * Math.pow(p - 1, 2); };

  async function setImg(el, src) {
    if (el.dataset.src === src) return;
    el.dataset.src = src; el.src = src;
    try { await el.decode(); } catch (e) { /* keep going */ }
  }
  const pop = (el, t, a, from = 1.5, dur = .3) => { el.style.opacity = P(t, a, a + .08); el.style.transform = `scale(${lerp(from, 1, eback(P(t, a, a + dur)))})`; };

  window.seek = async function (t) {
    const segs = R.segs;
    let i = segs.findIndex(s => t >= s.t0 && t < s.t1); if (i < 0) i = segs.length - 1;
    const s = segs[i], local = t - s.t0, dur = s.t1 - s.t0, p = local / dur;
    const f = Math.min(s.n, Math.floor(local * R.fps + 1e-6) + 1);
    await setImg($('fA'), `${s.dir}/${String(f).padStart(4, '0')}.jpg`);

    // ---- the footage: grade, push-in, punch on the cut, whip between montage shots
    const punch = 1 + 0.10 * (1 - eo(P(local, 0, 0.28)));
    const z = (1 + 0.05 * p) * punch;
    let ty = 0, blur = 0;
    const left = dur - local;
    if (i < 8 && left < 0.1) { const q = 1 - left / 0.1; ty = -150 * q * q; blur = 12 * q; }
    if (i > 0 && i < 9 && local < 0.1) { const q = 1 - local / 0.1; ty = 150 * q * q; blur = Math.max(blur, 12 * q); }
    let filt = R.night.includes(s.slot) ? 'contrast(1.1) saturate(1.06) brightness(1.1)' : 'contrast(1.07) saturate(1.15)';
    if (s.kind === 'INFO') filt += ` blur(${lerp(2, 18, eo(P(local, 0, 0.5)))}px) brightness(${lerp(.9, .5, eo(P(local, 0, 0.5)))})`;
    if (s.kind === 'CTA') filt += ` blur(${lerp(0, 6, eo(P(local, 0, 0.8)))}px) brightness(${lerp(1, .6, eo(P(local, 0, 0.8)))})`;
    if (blur) filt += ` blur(${blur.toFixed(1)}px)`;
    const A = $('fA');
    A.style.transform = `translateY(${ty.toFixed(1)}px) scale(${z.toFixed(4)})`;
    A.style.filter = filt;

    let fl = 0;
    if (i > 0 && local < 0.12 && [1, 4, 5, 8, 9].includes(i)) fl = .5 * (1 - local / 0.12);
    $('flash').style.opacity = fl.toFixed(3);
    $('dim').style.opacity = s.kind === 'INFO' ? .2 : s.kind === 'CTA' ? (.3 * eo(P(local, 0, .6))).toFixed(3) : 0;
    $('seal').style.opacity = i < 8 ? 1 : 0;

    // ---- titles over the montage
    const cap = $('cap0');
    if (i === 0) {
      $('pov').style.opacity = P(local, .12, .22);
      $('pov').style.transform = `scale(${lerp(1.7, 1, eback(P(local, .12, .4)))})`;
      if (cap.dataset.k !== 'hook') { cap.innerHTML = 'عطلة الشتاء...<br>في الجريد'; cap.dataset.k = 'hook'; }
      cap.style.top = '570px';
      cap.style.opacity = P(local, .45, .55) * (1 - P(local, dur - .1, dur));
      cap.style.clipPath = `inset(0 0 0 ${((1 - eo(P(local, .45, 1.0))) * 100).toFixed(1)}%)`;
      cap.style.transform = 'none';
    } else {
      $('pov').style.opacity = 0;
      if (i <= 7 && s.text) {
        if (cap.dataset.k !== String(i)) { cap.textContent = s.text; cap.dataset.k = String(i); }
        cap.style.top = '1160px'; cap.style.clipPath = 'none';
        const a = P(local, .08, .32);
        cap.style.opacity = (P(local, .08, .14) * (1 - P(local, dur - .12, dur))).toFixed(3);
        cap.style.transform = `scale(${lerp(1.3, 1, eback(a)).toFixed(4)})`;
      } else cap.style.opacity = 0;
    }

    // ---- the scout trail: how far along the Reel we are
    const prog = clamp(t / R.end);
    $('trailOn').setAttribute('x2', (900 - 900 * prog).toFixed(1));
    $('trailHead').setAttribute('cx', (900 - 900 * prog).toFixed(1));
    $('trail').style.opacity = i === 9 ? 1 - P(local, 0, .3) : 1;

    // ---- the facts
    const info = $('info');
    if (i === 8) {
      info.style.opacity = P(local, 0, .2) * (1 - P(local, dur - .15, dur));
      pop($('iTitle'), local, .05, 1.6, .35);
      $('iKick').style.opacity = P(local, .4, .6);
      for (let k = 0; k < 4; k++) {
        const st = .7 + k * R.beat, row = $('ir' + k);
        row.style.opacity = P(local, st, st + .14);
        row.style.transform = `translateX(${lerp(90, 0, eo(P(local, st, st + .3))).toFixed(1)}px)`;
      }
      const ps = .7 + 4 * R.beat;
      pop($('iPrice'), local, ps, 1.8, .35);
    } else info.style.opacity = 0;

    // ---- the call to action
    const cta = $('cta');
    if (i === 9) {
      cta.style.opacity = P(local, 0, .15);
      $('cLogos').style.opacity = P(local, .1, .35);
      pop($('cTitle'), local, .2, 1.7, .35);
      $('cKick').style.opacity = P(local, .6, .8);
      const qp = P(local, .85, 1.25);
      $('cQR').style.opacity = P(local, .85, .92);
      const pulse = local > 2 ? 1 + .018 * Math.sin((local - 2) * 4.2) : 1;
      $('cQR').style.transform = `scale(${(lerp(.55, 1, eback(qp)) * pulse).toFixed(4)})`;
      const sp = P(local, 1.45, 1.85);
      $('cSoc').style.opacity = sp;
      $('cSoc').style.transform = `translateY(${lerp(50, 0, eo(sp)).toFixed(1)}px)`;
    } else cta.style.opacity = 0;

    const fr = Math.round(t * 30);
    $('grain').style.backgroundPosition = `${(fr * 37) % 256}px ${(fr * 91) % 256}px`;
    return true;
  };
})();

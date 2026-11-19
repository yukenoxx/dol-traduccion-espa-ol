// Mide cuánto tarda cada cambio de pasaje hasta que la página queda quieta (juego + traducción).
// Resultado en window.__vel = [{pasaje, ms, largas}] ; "largas" = tiempo en tareas largas (>50 ms) del hilo principal.
window.medirVelocidad = async function (pasajes, vueltas = 2) {
  const { Engine } = SugarCube;
  let largas = 0;
  try { new PerformanceObserver(l => { for (const e of l.getEntries()) largas += e.duration; }).observe({ type: 'longtask', buffered: false }); } catch (e) {}
  const quieto = () => new Promise(res => {
    let t; const ob = new MutationObserver(() => { clearTimeout(t); t = setTimeout(fin, 250); });
    const fin = () => { ob.disconnect(); res(); };
    ob.observe(document.body, { subtree: true, childList: true, characterData: true });
    t = setTimeout(fin, 250);
  });
  const out = [];
  for (let v = 0; v < vueltas; v++) for (const p of pasajes) {
    largas = 0; const t0 = performance.now();
    try { Engine.play(p); } catch (e) {}
    await quieto();
    out.push({ pasaje: p, ms: Math.round(performance.now() - t0 - 250), largas: Math.round(largas) });
  }
  window.__vel = out;
  const prom = out.reduce((a, x) => a + x.ms, 0) / out.length;
  return { promedioMs: Math.round(prom), detalle: out };
};

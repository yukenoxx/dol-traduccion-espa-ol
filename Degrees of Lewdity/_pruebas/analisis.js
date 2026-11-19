// Resume los recorridos del bot (window.__cob y window.__cobPrev).
window.analizar = function () {
  const pant = [...(window.__cobPrev?.pantallas || []), ...(window.__cob?.pantallas || [])];
  let total = 0, ing = 0, conIngles = 0;
  const porPasaje = {};
  for (const p of pant) {
    total += p.total; ing += p.ing; if (p.malos.length) conIngles++;
    const q = porPasaje[p.pasaje] ||= { visitas: 0, total: 0, ing: 0, ejemplos: new Set() };
    q.visitas++; q.total += p.total; q.ing += p.ing; p.malos.forEach(m => q.ejemplos.size < 4 && q.ejemplos.add(m));
  }
  const peores = Object.entries(porPasaje).filter(([, q]) => q.ing > 0)
    .sort((a, b) => b[1].ing - a[1].ing).slice(0, 25)
    .map(([n, q]) => ({ pasaje: n, visitas: q.visitas, palabrasIngles: q.ing, pct: Math.round(100 * q.ing / q.total), ejemplos: [...q.ejemplos] }));
  // frases inglesas repetidas en varias pantallas (lo más visible)
  const frec = {};
  pant.forEach(p => p.malos.forEach(m => frec[m] = (frec[m] || 0) + 1));
  const repetidas = Object.entries(frec).sort((a, b) => b[1] - a[1]).slice(0, 25);
  return {
    pantallas: pant.length, pasajesDistintos: Object.keys(porPasaje).length,
    coberturaPalabras: +(100 * (1 - ing / total)).toFixed(1),
    pantallasSinIngles: +(100 * (1 - conIngles / pant.length)).toFixed(1),
    peores, repetidas
  };
};

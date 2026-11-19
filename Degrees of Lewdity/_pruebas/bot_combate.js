// Bot de COMBATE: arranca peleas una tras otra (enemigo generado al azar, a veces jugador hombre), elige acciones al
// azar en cada turno y junta las frases que salen, con cuántas veces aparece cada una y si están en inglés, mezcladas
// o con gramática sospechosa. No guarda partidas. Resultado: window.__comb; resumen con analizarCombate().
// Uso: window.__combMinutos = 10; luego cargar este script.
(async () => {
  const { State, Engine, Wikifier, Dialog } = SugarCube;
  const ING = new Set(await (await fetch('_pruebas/ingles.json')).json());
  const ESW = /[áéíóúñ¿¡]|\b(el|la|los|las|que|de|del|tu|tus|su|sus|con|para|por|una|un|es|se|te|y)\b/i;
  const SOSP = [/\b(su|sus|tu|tus) (el|la|los|las|él|ella)\b/i, /\b(sonríe|mira|da|entrega|ofrece|dice) a ti\b/i, /\bLos (hombre|mujer|chico|chica)\b/,
    /\b(un|el) (mujer|chica)\b/i, /\b(una|la) (hombre|chico)\b/i, /\bDe [A-Z]\w+ (vagina|pene|verga|boca|mano|culo)\b/, /\b(dar|decir) (él|ella)\b/i,
    /\bpersona con \w+ (mujer|hombre)\b/, /\b(Él|Ella)\b[^.!?]{0,50}[.!?]\s*\1\b/];
  const espera = ms => new Promise(r => setTimeout(r, ms));
  const wiki = s => { try { new Wikifier(document.createElement('div'), s); } catch (e) {} };
  const base = JSON.stringify(State.variables);
  const C = window.__comb = { combates: 0, turnos: 0, errores: [], frases: {}, todas: {}, inicio: Date.now(), fin: false };
  function clasificar(f) {
    const w = f.replace(/[^A-Za-z'áéíóúñÁÉÍÓÚÑ ]/g, ' ').split(/\s+/).filter(x => x.length > 1);
    const en = w.filter(x => ING.has(x.toLowerCase())).length;
    if (w.length >= 3 && en / w.length >= 0.6 && !ESW.test(f)) return 'inglés';
    if (en >= 2 && ESW.test(f) && /\b(the|your|you|with|and|his|her|their|is|are|into|from)\b/.test(f)) return 'mezcla';
    if (SOSP.some(r => r.test(f))) return 'sospechosa';
    return 'ok';
  }
  function anotar() {
    const p = document.querySelector('#passages'); if (!p) return;
    const txt = p.innerText || p.textContent;
    for (let f of txt.split(/(?<=[.!?"])\s+|\n+/)) {
      f = f.trim(); if (f.length < 12 || /^\(?\d/.test(f)) continue;
      C.todas[f] = (C.todas[f] || 0) + 1;
      const k = clasificar(f); if (k === 'ok') continue;
      const e = C.frases[f] || (C.frases[f] = { n: 0, tipo: k, pasaje: State.passage }); e.n++;
    }
  }
  const LIMITE = Date.now() + (window.__combMinutos || 5) * 60000;
  while (Date.now() < LIMITE && !window.__combStop) {
    // pelea nueva: estado limpio, a veces jugador hombre, enemigo nuevo
    Object.assign(State.variables, JSON.parse(base));
    if (C.combates % 3 === 2) Object.assign(State.variables.player, { gender: 'm', gender_appearance: 'm', sex: 'm', penisExist: true, vaginaExist: false, ballsExist: true });
    wiki(C.combates % 4 === 3 ? '<<generate1>><<generate2>><<person1>>' : '<<generate1>><<person1>>'); State.variables.molestationstart = 1;
    try { Engine.play('Street Molestation'); } catch (e) { C.errores.push('inicio: ' + e); }
    C.combates++; await espera(300);
    for (let t = 0; t < 60 && State.passage === 'Street Molestation' && !window.__combStop; t++) {
      if (document.querySelector('#ui-dialog.open')) try { Dialog.close(); } catch (e) {}
      if (document.querySelector('#passages .error-view, #passages .error')) { C.errores.push(State.passage); break; }
      anotar(); C.turnos++;
      // una acción al azar por grupo (radio buttons de cada parte del cuerpo)
      const grupos = {}; document.querySelectorAll('#passages input[type=radio]').forEach(r => (grupos[r.name] = grupos[r.name] || []).push(r));
      for (const g of Object.values(grupos)) { const r = g[Math.floor(Math.random() * g.length)]; r.click(); }
      const sig = document.querySelector('#next a') || [...document.querySelectorAll('#passages a')].find(a => /Siguiente|Next/.test(a.textContent));
      if (!sig) break; sig.click(); await espera(250);
    }
    anotar();   // pantalla final (eyaculación, escape...)
  }
  C.fin = true;
})();
window.analizarCombate = function (n = 40) {
  const C = window.__comb, L = Object.entries(C.frases).sort((a, b) => b[1].n - a[1].n);
  const por = {}; for (const [, v] of L) por[v.tipo] = (por[v.tipo] || 0) + v.n;
  return { combates: C.combates, turnos: C.turnos, errores: C.errores.length, frasesMalas: L.length, porTipo: por,
    peores: L.slice(0, n).map(([f, v]) => [v.n, v.tipo, f.slice(0, 160)]) };
};

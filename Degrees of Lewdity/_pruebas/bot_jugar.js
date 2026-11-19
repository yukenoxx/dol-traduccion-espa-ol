// Bot "jugador": juega de corrido desde una partida (sin saltar a escenas), eligiendo opciones al azar con
// preferencia por las que aún no probó, y mide el inglés visible en cada pantalla.
// Cada window.__jugarCambio pantallas aplica un perfil distinto (normal, corrupta, pura, hombre) para variar
// ropa, fama, actitud y transformaciones. Si se atasca (sin opciones o error), vuelve a un lugar central.
// Resultado en window.__jug; resumen con analizarJugar(). No guarda partidas.
(async () => {
  const { Story, State, Engine, Dialog, Wikifier } = SugarCube;
  const ING = new Set(await (await fetch('_pruebas/ingles.json')).json());
  const PROHIBIDOS = /cambiar a acciones|switch to|ajustes|guardar|cargar|reiniciar|opciones|settings|save|load|restart|exportar|importar|export|import|galer|créditos|logros|hazañas|depurar|debug|cheat|truco|shift|ayuda para|ignorar por ahora/i;
  const HUBS = ['Domus Street','Barb Street','Danube Street','Connudatus Street','High Street','Cliff Street','Oxford Street',
    'Nightingale Street','Wolf Street','Elk Street','Harvest Street','Mer Street','Starfish Street','Park','Beach',
    'School Front Courtyard','Hospital front','Forest','Temple','Orphanage','Shopping Centre','Commercial alleyways',
    'Industrial alleyways','Residential alleyways','Docks','Farmland','Moor','Lake','Canal','Bus station','Home Bedroom'].filter(n => Story.has(n));
  const MAX = window.__jugarMax || 2500, CAMBIO = window.__jugarCambio || 500, PAUSA = window.__jugarPausa || 900;
  const espera = ms => new Promise(res => {
    const fin = performance.now() + ms, ch = new MessageChannel();
    ch.port1.onmessage = () => performance.now() >= fin ? res() : ch.port2.postMessage(0);
    ch.port2.postMessage(0);
  });
  const wiki = s => { try { new Wikifier(document.createElement('div'), s); } catch (e) {} };
  const base = JSON.stringify(State.variables);
  const npcs = f => (State.variables.NPCName || []).forEach(f);
  const fama = v => { const F = State.variables.fame; if (F) for (const k of Object.keys(F)) if (typeof F[k] === 'number') F[k] = v; };
  const PERFILES = [
    ['normal', () => {}],
    ['corrupta', () => { wiki('<<clearAnimalTransformations>><<clearDivineTransformations>><<wolfTransform>><<demonTransform>>');
      Object.assign(State.variables, { promiscuity: 100, exhibitionism: 100, deviancy: 100, awareness: 900, submissive: 1700, purity: 0 });
      fama(900); npcs(n => Object.assign(n, { love: 80, lust: 90, dom: 70, trust: 60 })); }],
    ['pura', () => { wiki('<<clearAnimalTransformations>><<clearDivineTransformations>><<angelTransform>><<catTransform>>');
      Object.assign(State.variables, { promiscuity: 0, exhibitionism: 0, deviancy: 0, awareness: 0, submissive: 200, purity: 1000, trauma: 4500 });
      fama(0); npcs(n => Object.assign(n, { love: 90, lust: 10, dom: 10, trust: 80 })); }],
    ['hombre', () => { Object.assign(State.variables.player, { sex: 'm', gender: 'm', gender_body: 'm', penisExist: true, ballsExist: true, vaginaExist: false, penissize: 2, breastsize: 0 });
      wiki('<<clearAnimalTransformations>><<clearDivineTransformations>><<fallenTransform>><<cowTransform>>');
      Object.assign(State.variables, { promiscuity: 50, exhibitionism: 50, deviancy: 50, submissive: 1000 }); fama(400);
      npcs(n => Object.assign(n, { love: 40, lust: 60, dom: 90, rage: 60 })); }],
  ];
  function medir() {
    const w = document.createTreeWalker(document.querySelector('#passages'), NodeFilter.SHOW_TEXT);
    let total = 0, ing = 0, n; const malos = [];
    while ((n = w.nextNode())) {
      const p = n.parentElement;
      if (!p || p.closest('script,style') || !p.offsetParent) continue;
      const t = n.textContent.replace(/\s+/g, ' ').trim();
      if (/DoLP v\d/.test(t)) continue;
      const pal = t.match(/[A-Za-zÁÉÍÓÚáéíóúñÑüÜ']+/g) || [];
      if (!pal.length) continue;
      const e = pal.filter(x => ING.has(x.toLowerCase())).length;
      total += pal.length; ing += e;
      if (e >= 2 && e / pal.length >= 0.25) malos.push(t.slice(0, 200));
    }
    return { total, ing, malos, rotas: rotas() };
  }
  // Español roto que no se nota contando palabras en inglés
  const REGLAS = [
    ['artículo', /\b(un|el|del|al)\s+(mujer|chica|muchacha|perrita|gatita|señora|niña|dama|vaquera)\b/i],
    ['artículo', /\b(una|la)\s+(hombre|chico|muchacho|señor|perrito|gatito|vaquero)\b/i],
    ['duplicado', /\b(\p{L}{4,}(?: \p{L}{3,})?) de \1\b/iu],
    ['duplicado', /\b(\p{L}{3,}) \1\b/iu],
    ['pronombre', /\b\p{L}+(ar|er|ir|ía|ían|aba|aban)\s+(él|ella)\s+\p{Ll}/u],
    ['pronombre', /\b(él|ella) (propio|propia|maestro|amo|mano|pata|boca|cara)\b/],
    ['tu-plural', /\btu (pantalones|calzones|tenis|calcetines|zapatos|botas|medias|lentes|aretes|guantes|shorts|pechos|senos|nalgas|piernas|manos|brazos|pies|ojos|labios|dedos|muslos|caderas|hombros|mejillas|pezones|formadores)\b/i],
    ['nota', /\bUn[*+-]/],
    ['tú-sujeto', /(^|[.!?"]\s*)Tú (eres|estás|tienes|decides|puedes|ves|sientes|oyes|escuchas|sacudes)\b/u],
    ['mezcla', /\b(is|are|was|were|the|your|you're|with|very|about|and|of)\b.*[áéíóúñ¿¡]|[áéíóúñ¿¡].*\b(is|are|was|were|the|your|you're|with|very|about)\b/],
    ['un-la', /\bun (el|la|los|las)\b/],
  ];
  function rotas() {
    const out = [];
    for (const l of document.querySelector('#passages').innerText.split('\n')) {
      const t = l.trim(); if (t.length < 4 || /DoLP v\d/.test(t)) continue;
      for (const [nom, re] of REGLAS) if (re.test(t)) { out.push([nom, t.slice(0, 220)]); break; }
    }
    return out;
  }
  const conError = () => !!document.querySelector('#passages .error-view, #passages .error') || /Error \(/.test(document.querySelector('#passages').innerText.slice(0, 300));
  const usados = new Map();   // texto de opción -> veces elegida
  const R = window.__jug = { pantallas: [], errores: [], perfil: '', fin: false, atascos: 0, inicio: Date.now() };
  const aHub = () => { R.atascos++; try { Engine.play(HUBS[Math.floor(Math.random() * HUBS.length)]); } catch (e) {} };

  const LIMITE = Date.now() + (window.__jugarMinutos || 0) * 60000;   // si se da __jugarMinutos, manda el tiempo
  for (let paso = 0; (window.__jugarMinutos ? Date.now() < LIMITE : paso < MAX) && !window.__jugarStop; paso++) {
    if (paso % CAMBIO === 0) {
      const [nom, f] = PERFILES[(paso / CAMBIO) % PERFILES.length];
      Object.assign(State.variables, JSON.parse(base)); try { f(); } catch (e) {}
      R.perfil = nom; aHub(); await espera(PAUSA);
    }
    try {
      if (document.querySelector('#ui-dialog.open')) try { Dialog.close(); } catch (e) {}
      if (conError()) { R.errores.push(State.passage); aHub(); await espera(PAUSA); continue; }
      R.pantallas.push({ perfil: R.perfil, pasaje: State.passage, ...medir() });
      const links = [...document.querySelectorAll('#passages a')].filter(a => a.offsetParent && a.textContent.trim() && !PROHIBIDOS.test(a.textContent));
      if (!links.length) { aHub(); await espera(PAUSA); continue; }
      // atascado (40 pantallas seguidas en el mismo pasaje, p. ej. un combate que no avanza): a una calle
      const ult40 = R.pantallas.slice(-40);
      if (ult40.length === 40 && ult40.every(x => x.pasaje === State.passage)) { aHub(); await espera(PAUSA); continue; }
      // preferir opciones menos usadas (explorar), con algo de azar
      links.sort((a, b) => (usados.get(a.textContent) || 0) - (usados.get(b.textContent) || 0) + (Math.random() - .5) * 2);
      const el = links[0]; usados.set(el.textContent, (usados.get(el.textContent) || 0) + 1);
      // por si la pestaña se cuelga: último clic y resumen cada 50 pantallas en localStorage
      try {
        localStorage.setItem('__jugUlt', State.passage + ' -> ' + el.textContent.trim());
        if (paso % 50 === 0) localStorage.setItem('__jugRes', JSON.stringify({ ...window.analizarJugar(), bucles: window.__traduccionBucle || [] }));
      } catch (e) {}
      el.click();
      await espera(PAUSA);
    } catch (ex) { R.errores.push('excepción: ' + State.passage); try { aHub(); } catch (e) {} await espera(PAUSA); }
  }
  R.fin = true;
})();

window.analizarJugar = function () {
  const J = window.__jug; const por = {}; const frec = {}, pas = {}, rot = {}, rotPas = {};
  let t = 0, i = 0, con = 0;
  for (const s of J.pantallas) {
    t += s.total; i += s.ing; if (s.malos.length) con++;
    const p = por[s.perfil] ||= { t: 0, i: 0, n: 0 }; p.t += s.total; p.i += s.ing; p.n++;
    s.malos.forEach(m => { frec[m] = (frec[m] || 0) + 1; pas[m] = s.pasaje; });
    (s.rotas || []).forEach(([r, m]) => { const k = r + ' | ' + m; rot[k] = (rot[k] || 0) + 1; rotPas[k] = s.pasaje; });
  }
  const pantRotas = J.pantallas.filter(s => s.rotas && s.rotas.length).length;
  return {
    pantallas: J.pantallas.length, pasajesDistintos: new Set(J.pantallas.map(s => s.pasaje)).size,
    minutos: Math.round((Date.now() - J.inicio) / 60000), atascos: J.atascos, errores: J.errores.length,
    palabras: +(100 * (1 - i / t)).toFixed(1), sinIngles: +(100 * (1 - con / J.pantallas.length)).toFixed(1),
    perfiles: Object.fromEntries(Object.entries(por).map(([k, p]) => [k, { pantallas: p.n, palabras: +(100 * (1 - p.i / p.t)).toFixed(1) }])),
    frases: Object.entries(frec).sort((a, b) => b[1] - a[1]).map(([m, c]) => [c, pas[m], m]),
    sinRotas: +(100 * (1 - pantRotas / J.pantallas.length)).toFixed(1),
    rotas: Object.entries(rot).sort((a, b) => b[1] - a[1]).map(([m, c]) => [c, rotPas[m], m]),
  };
};

// Bot con partidas avanzadas: aplica perfiles (transformaciones, fama, relaciones, estadísticas, sexo)
// con los mismos widgets del menú Cheats del juego, y recorre escenas por zona más profundo (combate largo).
// Resultado en window.__ava. Solo usa una partida de prueba en memoria: no guarda nada.
(async () => {
  const { Story, State, Engine, Dialog, Wikifier } = SugarCube;
  const ING = new Set(await (await fetch('_pruebas/ingles.json')).json());
  const PROHIBIDOS = /ajustes|guardar|cargar|reiniciar|opciones|settings|save|load|restart|exportar|importar|galer|créditos|logros|hazañas|depurar|debug|cheat|truco|shift/i;
  const ZONAS = {
    escuela: /^(School|Classroom|English|Maths|Science|History|Swimming|Hallways|Canteen|Library|Headteacher|Leighton|Sirris|Winter|Doren|River|Rest Room|Changing Room|Locker|Gym|Playground|Courtyard)/i,
    robin: /Robin/i, kylar: /Kylar/i, whitney: /Whitney/i, eden: /Eden/i, avery: /Avery/i, sydney: /Sydney/i,
    granja: /Farm|Alex|Remy|Livestock/i, templo: /Temple|Jordan/i,
    combate: /Rape|Molestation|Combat|Encounter|Ejaculation|Struggle|Tentacle/i,
    bosque: /Forest|Wolf|Lake|Moor|Wraith/i, mar: /Sea|Pirate|Zephyr|Ocean/i, prision: /Prison|Asylum|Harper/i,
    trabajo: /Brothel|Strip Club|Pub|Cafe|Dance|Spa|Docks|Shop|Briar|Bailey|Landry/i,
    hogar: /Orphanage|Home|Bedroom|Mirror|Wardrobe|Bath/i,
  };
  const N = window.__avaN || 12, PASOS = window.__avaPasos || 6, PASOS_COMBATE = 14;
  const espera = ms => new Promise(res => {
    const fin = performance.now() + ms, ch = new MessageChannel();
    ch.port1.onmessage = () => performance.now() >= fin ? res() : ch.port2.postMessage(0);
    ch.port2.postMessage(0);
  });
  const wiki = s => { try { new Wikifier(document.createElement('div'), s); } catch (e) {} };
  const todas = Story.lookupWith(p => !p.tags.includes('widget')).map(p => p.title);
  const base = JSON.stringify(State.variables);

  function npcs(f) { (State.variables.NPCName || []).forEach(f); }
  function fama(v) { const F = State.variables.fame; if (F) for (const k of Object.keys(F)) if (typeof F[k] === 'number') F[k] = v; }
  function stats(o) { Object.assign(State.variables, o); }
  const PERFILES = {
    corrupta: () => {
      wiki('<<clearAnimalTransformations>><<clearDivineTransformations>><<wolfTransform>><<demonTransform>>');
      stats({ promiscuity: 100, exhibitionism: 100, deviancy: 100, awareness: 900, submissive: 1700, purity: 0,
        beauty: 9000, money: 5000000, crime: 20000, delinquency: 900, masochism: 1000 });
      fama(900);
      npcs(n => Object.assign(n, { love: 80, lust: 90, dom: 70, trust: 60, rage: 0, trauma: 0 }));
    },
    pura: () => {
      wiki('<<clearAnimalTransformations>><<clearDivineTransformations>><<angelTransform>><<catTransform>>');
      stats({ promiscuity: 0, exhibitionism: 0, deviancy: 0, awareness: 0, submissive: 200, purity: 1000,
        trauma: 4500, stress: 9000, control: 200, money: 300 });
      fama(0); State.variables.fame && (State.variables.fame.good = 900);
      npcs(n => Object.assign(n, { love: 90, lust: 10, dom: 10, trust: 80, rage: 0, trauma: 30 }));
    },
    hombre: () => {
      const p = State.variables.player;
      Object.assign(p, { sex: 'm', gender: 'm', gender_body: 'm', penisExist: true, ballsExist: true, vaginaExist: false, penissize: 2, breastsize: 0 });
      wiki('<<clearAnimalTransformations>><<clearDivineTransformations>><<fallenTransform>><<cowTransform>>');
      stats({ promiscuity: 50, exhibitionism: 50, deviancy: 50, awareness: 500, submissive: 1000, purity: 300 });
      fama(400);
      npcs(n => Object.assign(n, { love: 40, lust: 60, dom: 90, trust: 20, rage: 60 }));
    },
  };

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
    return { total, ing, malos };
  }
  const conError = () => !!document.querySelector('#passages .error-view, #passages .error') || /Error \(/.test(document.querySelector('#passages').innerText.slice(0, 300));

  const R = window.__ava = { perfiles: {}, fin: false, actual: '' };
  for (const [perfil, aplicar] of Object.entries(PERFILES)) {
    if (window.__avaSolo && !window.__avaSolo.includes(perfil)) continue;
    Object.assign(State.variables, JSON.parse(base));
    aplicar();
    const estado = JSON.stringify(State.variables);
    const P = R.perfiles[perfil] = { pantallas: [], errores: 0, ejemplosError: [] };
    for (const [zona, re] of Object.entries(ZONAS)) {
      const lista = todas.filter(t => re.test(t)).sort(() => Math.random() - .5).slice(0, N);
      const pasos = zona === 'combate' ? PASOS_COMBATE : PASOS;
      for (const titulo of lista) {
        if (window.__avaStop) break;
        R.actual = `${perfil}/${zona}/${titulo}`;
        try {
          Object.assign(State.variables, JSON.parse(estado));
          Engine.play(titulo);
          await espera(900);
          for (let paso = 0; paso < pasos; paso++) {
            if (document.querySelector('#ui-dialog.open')) try { Dialog.close(); } catch (e) {}
            if (conError()) { P.errores++; P.ejemplosError.length < 15 && P.ejemplosError.push(State.passage); break; }
            P.pantallas.push({ zona, pasaje: State.passage, ...medir() });
            const links = [...document.querySelectorAll('#passages a')].filter(a => a.offsetParent && a.textContent.trim() && !PROHIBIDOS.test(a.textContent));
            if (!links.length) break;
            links[Math.floor(Math.random() * links.length)].click();
            await espera(900);
          }
        } catch (ex) { P.errores++; }
      }
    }
  }
  R.fin = true;
})();

window.analizarAva = function () {
  const out = {}; const frec = {}; const pas = {};
  for (const [perfil, P] of Object.entries(window.__ava.perfiles)) {
    let total = 0, ing = 0, con = 0; const zonas = {};
    for (const s of P.pantallas) {
      total += s.total; ing += s.ing; if (s.malos.length) con++;
      const z = zonas[s.zona] ||= { t: 0, i: 0 }; z.t += s.total; z.i += s.ing;
      s.malos.forEach(m => { frec[m] = (frec[m] || 0) + 1; pas[m] = s.pasaje; });
    }
    out[perfil] = { pantallas: P.pantallas.length, errores: P.errores, palabras: +(100 * (1 - ing / total)).toFixed(1),
      sinIngles: +(100 * (1 - con / P.pantallas.length)).toFixed(1),
      zonas: Object.fromEntries(Object.entries(zonas).map(([k, z]) => [k, +(100 * (1 - z.i / z.t)).toFixed(1)])) };
  }
  out.frases = Object.entries(frec).sort((a, b) => b[1] - a[1]).map(([m, c]) => [c, pas[m], m]);
  return out;
};

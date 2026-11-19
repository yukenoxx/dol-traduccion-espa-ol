// Bot de cobertura: recorre el juego al azar y mide inglés visible por pantalla.
(async () => {
  const { Story, State, Engine, Dialog } = SugarCube;
  const ING = new Set(await (await fetch('_pruebas/ingles.json')).json());
  const PROHIBIDOS = /ajustes|guardar|cargar|reiniciar|opciones|settings|save|load|restart|exportar|importar|galer|créditos|logros|hazañas|depurar|debug|cheat|truco|shift/i;
  const HUBS = ['Domus Street','Barb Street','Danube Street','Connudatus Street','High Street','Cliff Street','Oxford Street',
    'Nightingale Street','Wolf Street','Elk Street','Harvest Street','Mer Street','Starfish Street','Park','Beach',
    'School Front Courtyard','Hospital front','Forest','Temple','Orphanage','Shopping Centre','Commercial alleyways',
    'Industrial alleyways','Residential alleyways','Cafe','Brothel','Strip Club','Dance Studio','Arcade','Museum',
    'Docks','Farmland','Moor','Lake','Canal','Library','Pub','Pound','Flats','Bus station','Home Bedroom'].filter(n => Story.has(n));

  function medir() {
    const raiz = document.querySelector('#passages');
    const w = document.createTreeWalker(raiz, NodeFilter.SHOW_TEXT);
    let total = 0, ing = 0; const malos = [];
    let n;
    while ((n = w.nextNode())) {
      const p = n.parentElement;
      if (!p || p.closest('script,style') || !p.offsetParent) continue;
      const t = n.textContent.replace(/\s+/g, ' ').trim();
      if (/DoLP v\d/.test(t)) continue;
      const pal = t.match(/[A-Za-zÁÉÍÓÚáéíóúñÑüÜ']+/g) || [];
      if (!pal.length) continue;
      const e = pal.filter(x => ING.has(x.toLowerCase())).length;
      total += pal.length; ing += e;
      if (e >= 2 && e / pal.length >= 0.25) malos.push(t.slice(0, 160));
    }
    return { total, ing, malos };
  }

  const R = window.__cob = { pasos: 0, pantallas: [], errores: 0, fin: false, saltos: 0 };
  // Espera sin setTimeout: con el panel oculto el navegador frena los temporizadores.
  const espera = ms => new Promise(res => {
    const fin = performance.now() + ms, ch = new MessageChannel();
    ch.port1.onmessage = () => performance.now() >= fin ? res() : ch.port2.postMessage(0);
    ch.port2.postMessage(0);
  });
  const MAX = window.__cobMax || 400;
  let ultimo = '', repetido = 0;
  for (let i = 0; i < MAX && !window.__cobStop; i++) {
    try {
      const m = medir();
      R.pantallas.push({ pasaje: State.passage, ...m });
      R.pasos++;
      if (State.passage === ultimo) repetido++; else repetido = 0;
      ultimo = State.passage;
      const links = [...document.querySelectorAll('#passages a')].filter(a => a.offsetParent && a.textContent.trim() && !PROHIBIDOS.test(a.textContent));
      if (!links.length || repetido > 3 || Math.random() < 0.04) {
        R.saltos++;
        Engine.play(HUBS[Math.floor(Math.random() * HUBS.length)]);
      } else {
        links[Math.floor(Math.random() * links.length)].click();
      }
    } catch (ex) {
      R.errores++; R.ultimoError = String(ex).slice(0, 200);
      try { Engine.play(HUBS[0]); } catch (e2) {}
    }
    await espera(700);
    // Cerrar diálogos que se abran
    if (document.querySelector('#ui-dialog.open')) try { Dialog.close(); } catch (e) {}
  }
  R.fin = true;
})();

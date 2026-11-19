// Bot dirigido: entra a escenas al azar de cada zona (con Engine.play) y mide inglés visible.
(async () => {
  const { Story, State, Engine, Dialog } = SugarCube;
  const ING = new Set(await (await fetch('_pruebas/ingles.json')).json());
  const PROHIBIDOS = /ajustes|guardar|cargar|reiniciar|opciones|settings|save|load|restart|exportar|importar|galer|créditos|logros|hazañas|depurar|debug|cheat|truco|shift/i;
  const ZONAS = {
    escuela: /^(School|Classroom|English|Maths|Science|History|Swimming|Hallways|Canteen|Library|Headteacher|Leighton|Sirris|Winter|Doren|River|Rest Room|Changing Room|Locker|Gym|Playground|Courtyard)/i,
    robin: /Robin/i, kylar: /Kylar/i, whitney: /Whitney/i, eden: /Eden/i, avery: /Avery/i,
    granja: /Farm|Alex|Remy|Livestock/i, templo: /Temple|Sydney|Jordan/i,
    combate: /Rape|Molestation|Combat|Encounter|Ejaculation|Struggle|Tentacle/i,
    bosque: /Forest|Wolf|Lake|Moor|Wraith/i, mar: /Sea|Pirate|Zephyr|Ocean/i, prision: /Prison|Asylum|Harper/i,
  };
  const N = window.__zonaN || 35;
  const espera = ms => new Promise(res => {
    const fin = performance.now() + ms, ch = new MessageChannel();
    ch.port1.onmessage = () => performance.now() >= fin ? res() : ch.port2.postMessage(0);
    ch.port2.postMessage(0);
  });
  const todas = Story.lookupWith(p => !p.tags.includes('widget')).map(p => p.title);
  const estado0 = JSON.stringify(State.variables);   // estado de una partida normal, para restaurar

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

  const R = window.__zon = { zonas: {}, fin: false };
  for (const [zona, re] of Object.entries(ZONAS)) {
    if (window.__zonasSolo && !window.__zonasSolo.includes(zona)) continue;
    const lista = todas.filter(t => re.test(t)).sort(() => Math.random() - .5).slice(0, N);
    const Z = R.zonas[zona] = { pantallas: [], errores: 0 };
    for (const titulo of lista) {
      if (window.__zonStop) break;
      try {
        Object.assign(State.variables, JSON.parse(estado0));
        Engine.play(titulo);
        await espera(900);
        for (let paso = 0; paso < 3; paso++) {
          if (document.querySelector('#ui-dialog.open')) try { Dialog.close(); } catch (e) {}
          if (conError()) { Z.errores++; break; }
          Z.pantallas.push({ pasaje: State.passage, ...medir() });
          const links = [...document.querySelectorAll('#passages a')].filter(a => a.offsetParent && a.textContent.trim() && !PROHIBIDOS.test(a.textContent));
          if (!links.length) break;
          links[Math.floor(Math.random() * links.length)].click();
          await espera(900);
        }
      } catch (ex) { Z.errores++; }
    }
  }
  R.fin = true;
})();

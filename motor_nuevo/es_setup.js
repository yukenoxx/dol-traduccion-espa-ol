/* Motor nuevo (español): funciones de apoyo para los widgets traducidos. Se agrega al final del script del juego.
   setup.es.persona(...) arma la descripción de un PNJ genérico en español con concordancia de género. */
setup.es = setup.es || {};
setup.es.adj = __ADJETIVOS__;  /* {inglés: [masculino, femenino]} */
setup.es.sust = { man: ['hombre', false], woman: ['mujer', true], boy: ['chico', false], girl: ['chica', true], person: ['persona', true] };
setup.es.rol = { thug: ['matón', false], pirate: ['pirata', false], islander: ['isleño', false], janitor: ['conserje', false],
	scientist: ['científico', false], nurse: ['enfermero', false], employee: ['empleado', false], dancer: ['bailarín', false],
	sleeper: ['durmiente', false], 'old islander': ['viejo isleño', false], guard: ['guardia', false], doctor: ['doctor', false],
	student: ['estudiante', false], teacher: ['profesor', false], farmhand: ['peón', false], monk: ['monje', false], nun: ['monja', true] };
setup.es.rolFem = { pirate: 'pirata', islander: 'isleña', janitor: 'conserje', scientist: 'científica', nurse: 'enfermera', employee: 'empleada',
	dancer: 'bailarina', sleeper: 'durmiente', 'old islander': 'vieja isleña', guard: 'guardia', doctor: 'doctora', student: 'estudiante',
	teacher: 'profesora', farmhand: 'peona', thug: 'matona' };
setup.es.tipo = { wolf: 'lobo', dog: 'perro', cat: 'gato', fox: 'zorro', cow: 'vaca', bull: 'toro', pig: 'cerdo', boar: 'jabalí', bear: 'oso',
	bunny: 'conejo', lizard: 'lagarto', dolphin: 'delfín', spider: 'araña', hawk: 'halcón', horse: 'caballo', snake: 'serpiente', deer: 'ciervo' };
/* desc: $description; tipo: $NPCList[i].type; nombrado: $npc_named; rol: $role; pron: $pronoun; adulto: $npcadult */
setup.es.persona = function (desc, tipo, nombrado, rol, pron, adulto, arg, sinAdj) {
	if (nombrado === 1) return desc;
	const fem = pron === 'f';
	let nombre, femNombre;
	if (rol && rol !== 'normal') {
		femNombre = fem && setup.es.rolFem[rol] !== undefined;
		nombre = femNombre ? setup.es.rolFem[rol] : (setup.es.rol[rol] ? setup.es.rol[rol][0] : rol);
		femNombre = femNombre || (setup.es.rol[rol] && setup.es.rol[rol][1]);
	} else if (pron === 'm') { nombre = adulto === 1 ? 'hombre' : 'chico'; femNombre = false; }
	else if (pron === 'f') { nombre = adulto === 1 ? 'mujer' : 'chica'; femNombre = true; }
	else { nombre = 'persona'; femNombre = true; }
	if (tipo && tipo !== 'human' && arg !== 'normal') nombre += ' ' + (setup.es.tipo[tipo] || tipo);
	if (sinAdj) return nombre;
	const a = setup.es.adj[desc];
	const adj = a ? a[femNombre ? 1 : 0] : (desc || '');
	return adj ? nombre + ' ' + adj : nombre;
};
/* artículo para la persona actual según el sustantivo que imprime <<person>> ("una persona", "un matón") */
setup.es.femPersona = function (rol, pron) {
	if (rol && rol !== 'normal') return pron === 'f' ? setup.es.rolFem[rol] !== undefined : !!(setup.es.rol[rol] && setup.es.rol[rol][1]);
	return pron === 'f' || (pron !== 'm');
};

/* Partes del cuerpo del jugador (<<bottom>>, <<penis>>, <<pussy>>, <<genitals>>, <<breasts>>, <<nipples>>...).
   Los widgets arman en inglés "adjetivos + sustantivo" ("sensitive slender ass"); aquí se pasa a español con el sustantivo
   primero y los adjetivos concordados ("culo esbelto y sensible"). Sustantivos de género fijo por familia (pene/pito/miembro,
   vagina/vulva/concha) para que la concordancia fuera del widget no cambie al azar. _text_output sigue en inglés (lo leen otros widgets). */
setup.es.cuerpoN = { ass: ['culo', 'm', 's'], bum: ['trasero', 'm', 's'], butt: ['trasero', 'm', 's'], breasts: ['pechos', 'm', 'p'],
	nipples: ['pezones', 'm', 'p'], nipple: ['pezón', 'm', 's'], chest: ['pecho', 'm', 's'], penis: ['pene', 'm', 's'], dick: ['verga', 'f', 's'],
	cock: ['verga', 'f', 's'], 'strap-on': ['strap-on', 'm', 's'], vagina: ['vagina', 'f', 's'], pussy: ['vulva', 'f', 's'], quim: ['concha', 'f', 's'],
	slit: ['rajita', 'f', 's'], clit: ['clítoris', 'm', 's'], labia: ['labios', 'm', 'p'], lips: ['labios', 'm', 'p'], anus: ['ano', 'm', 's'],
	genitals: ['genitales', 'm', 'p'], thighs: ['muslos', 'm', 'p'], thigh: ['muslo', 'm', 's'], breast: ['pecho', 'm', 's'], bottom: ['trasero', 'm', 's'], balls: ['testículos', 'm', 'p'] };
/* adjetivo: masculino singular; los que no cambian llevan '=' */
setup.es.cuerpoA = { knotted: 'con nudo=', canine: 'canino', equine: 'equino', ruined: 'arruinado', torn: 'roto', tattered: 'andrajoso', frayed: 'deshilachado', soaked: 'empapado', big: 'grande=', little: 'pequeño', 'visibly aroused': 'visiblemente excitado', hefty: 'robusto', thick: 'grueso', average: 'normal=', girthy: 'grueso', long: 'largo', short: 'corto', veiny: 'venoso', meaty: 'carnoso', slender: 'esbelto', slim: 'delgado', modest: 'modesto', cushioned: 'acolchado', soft: 'suave=', round: 'redondo',
	plump: 'rollizo', large: 'grande=', huge: 'enorme=', budding: 'incipiente=', tiny: 'diminuto', small: 'pequeño', pert: 'firme=', full: 'lleno',
	ample: 'amplio', massive: 'masivo', gigantic: 'gigantesco', enormous: 'enorme=', micro: 'micro=', mini: 'mini=', normal: '', sensitive: 'sensible=',
	tender: 'delicado', receptive: 'receptivo', dripping: 'goteante=', tortured: 'torturado', spent: 'agotado', twitching: 'palpitante=',
	tired: 'cansado', tingling: 'hormigueante=', parasitic: 'parasitado', sealed: 'sellado', caged: 'enjaulado', virgin: 'virgen=',
	'visibly aroused': 'visiblemente excitado', aroused: 'excitado', bushy: 'velludo', erect: 'erecto', hard: 'duro', throbbing: 'palpitante=',
	swollen: 'hinchado', wet: 'mojado', exposed: 'expuesto', visible: 'visible=', bare: 'desnudo', naked: 'desnudo', flat: 'plano' };
setup.es.concordar = function (a, g, n) {
	if (a.endsWith('=')) return a.slice(0, -1) + (n === 'p' ? (/[aeiouáéíóú]$/.test(a.slice(0, -1)) ? 's' : 'es') : '');
	// plural: vocal + s; consonante + es (azul -> azules, marrón -> marrones, feliz -> felices)
	const pl = w => /[aeiouáéíóú]$/.test(w) ? w + 's' : /z$/.test(w) ? w.slice(0, -1) + 'ces' : w.replace(/ó(n)$/, 'o$1').replace(/á(n)$/, 'a$1') + 'es';
	return a.split(' ').map((w, i, l) => { if (i < l.length - 1) return w; const b = g === 'f' ? w.replace(/o$/, 'a') : w; return n === 'p' ? pl(b) : b; }).join(' ');
};
setup.es.lista = l => l.length < 2 ? (l[0] || '') : l.slice(0, -1).join(', ') + ' y ' + l[l.length - 1];
/* una frase "adj adj sustantivo" -> {txt, g, n}; null si no se reconoce */
setup.es.parte = function (t) {
	t = String(t).trim().replace(/\s+/g, ' ');
	const p = t.split(' ');
	let nom = null, k = p.length;
	for (let j = Math.max(0, p.length - 2); j < p.length && !nom; j++) { const c = p.slice(j).join(' ').toLowerCase(); if (setup.es.cuerpoN[c]) { nom = setup.es.cuerpoN[c]; k = j; } }
	if (!nom) {
		const pr = setup.es.prendas && setup.es.prendas[t.toLowerCase()]; return pr ? { txt: pr[0], g: pr[1], n: pr[2] } : null;
	}
	const [es, g, n] = nom; const adj = [];
	const resto = p.slice(0, k).join(' ').replace(/,/g, '').replace(/ and /g, ' ');
	const ws = resto ? resto.split(' ') : [];
	for (let i = 0; i < ws.length; i++) {
		const dos = ws[i] + ' ' + (ws[i + 1] || '');
		if (setup.es.cuerpoA[dos] !== undefined) { if (setup.es.cuerpoA[dos]) adj.push(setup.es.concordar(setup.es.cuerpoA[dos], g, n)); i++; continue; }
		const a = setup.es.cuerpoA[ws[i].toLowerCase()];
		if (a === undefined) return null;
		if (a) adj.push(setup.es.concordar(a, g, n));
	}
	/* el tamaño va pegado al sustantivo, la sensibilidad al final ("culo esbelto y sensible") */
	const sens = /^(sensibles?|delicad[oa]s?|receptiv[oa]s?)$/;
	adj.sort((x, y) => sens.test(x) - sens.test(y));
	return { txt: es + (adj.length ? ' ' + setup.es.lista(adj) : ''), g, n };
};
setup.es.cuerpo = function (t) {
	if (!t) return t;
	const partes = String(t).split(/ and (?:your )?/);
	const r = partes.map(setup.es.parte);
	if (r.some(x => !x)) return t;
	return r.map((x, i) => i ? (x.n === 'p' ? 'tus ' : 'tu ') + x.txt : x.txt).join(' y ');
};
/* <<lewdness>>: "exposed breasts and your visible penis" -> "pechos expuestos y tu pene visible" */
setup.es.lewd = function (t) {
	if (t === 'lewdness') return 'lascivia';
	const m = String(t).match(/^(visible|exposed) (.+?)(?: (?:and|y) (your )?(?:(visible|exposed) )?(.+))?$/);
	if (!m) return t;
	const prA = setup.es.datoPrenda ? setup.es.datoPrenda(m[2]) : null;
	const a = setup.es.parte(m[2]) || (prA && prA.txt !== m[2] ? prA : null); if (!a) return t;
	const adj = w => w === 'visible' ? 'visible=' : 'expuesto';
	let out = a.txt + ' ' + setup.es.concordar(adj(m[1]), a.g, a.n);
	if (m[5]) {
		// la segunda parte puede ser una prenda ("visible nipples and school swimsuit bottom")
		const pr = setup.es.prendas && setup.es.prendas[m[5].toLowerCase()];
		const prB = setup.es.datoPrenda ? setup.es.datoPrenda(m[5]) : null;
		const b = setup.es.parte(m[5]) || (pr ? { txt: pr[0], g: pr[1], n: pr[2] } : null) || (prB && prB.txt !== m[5] ? prB : null); if (!b) return t;
		out += ' y ' + (m[3] ? (b.n === 'p' ? 'tus ' : 'tu ') : '') + b.txt + (m[4] ? ' ' + setup.es.concordar(adj(m[4]), b.g, b.n) : '');
	}
	return out;
};
setup.es.prendas = __PRENDAS__;
/* prendas que faltaban en ropa.json (nombre en minúsculas -> [texto, género, número]) */
Object.assign(setup.es.prendas, {
	'victorian maid dress': ['vestido de sirvienta victoriana', 'm', 's'], 'victorian maid skirt': ['falda de sirvienta victoriana', 'f', 's'],
	'victorian maid cap': ['cofia de sirvienta victoriana', 'f', 's'], 'g-string': ['tanga de hilo', 'f', 's'],
	"whitney's collar": ['collar de Whitney', 'm', 's'], "whitney's collar with leash": ['collar de Whitney con correa', 'm', 's'],
	'riding trousers': ['pantalones de montar', 'm', 'p'], 'sweater vest': ['chaleco de suéter', 'm', 's'],
	'school swimsuit bottom': ['parte de abajo del traje de baño escolar', 'f', 's'], 'swimsuit bottom': ['parte de abajo del traje de baño', 'f', 's'],
	'classic solitaire faux jewel pendant': ['colgante solitario clásico de joya falsa', 'm', 's'],
	'classic solitaire diamond pendant': ['colgante solitario clásico de diamante', 'm', 's'],
	'classic solitaire ruby pendant': ['colgante solitario clásico de rubí', 'm', 's'],
	'classic solitaire emerald pendant': ['colgante solitario clásico de esmeralda', 'm', 's'],
	'classic solitaire sapphire pendant': ['colgante solitario clásico de zafiro', 'm', 's'],
	'classic solitaire aquamarine pendant': ['colgante solitario clásico de aguamarina', 'm', 's'],
	'classic solitaire tanzanite pendant': ['colgante solitario clásico de tanzanita', 'm', 's'],
	'classic solitaire topaz pendant': ['colgante solitario clásico de topacio', 'm', 's'],
	'classic solitaire amethyst pendant': ['colgante solitario clásico de amatista', 'm', 's'],
	'classic solitaire spinel pendant': ['colgante solitario clásico de espinela', 'm', 's'],
});

/* Combate: nombres de enemigos en español con artículo concordado (<<He>> en su primera mención, <<combatperson>>,
   <<combatpersons>>, <<beasttype>>). Las variables del juego siguen en inglés; solo cambia lo que se imprime. */
setup.es.tipoExtra = { centaur: 'centauro', harpy: 'arpía', creature: 'criatura', plant: 'planta', tentacle: 'tentáculo', slime: 'baba',
	human: 'humano', wraith: 'espectro' };
setup.es.nomFem = /^(chica|mujer|persona|araña|serpiente|vaca|arpía|criatura|planta|baba|figura|loba|perra|gata|zorra|osa|yegua|cierva|halcona|matona|monja)\b/;
setup.es.tipoEs = function (t) {
	if (!t) return t;
	const k = String(t).toLowerCase();
	if (setup.es.tipo[k]) return setup.es.tipo[k];
	if (setup.es.tipoExtra[k]) return setup.es.tipoExtra[k];
	const m = k.match(/^(\w+?)(boy|girl)$/);
	if (m && (setup.es.tipo[m[1]] || setup.es.tipoExtra[m[1]])) return (m[2] === 'boy' ? 'chico ' : 'chica ') + (setup.es.tipo[m[1]] || setup.es.tipoExtra[m[1]]);
	return t;
};
setup.es.bestiaA = {"agile": "ágil=", "aquatic": "acuático", "broad": "ancho", "broad-chested": "de pecho ancho=", "broad-shouldered": "de hombros anchos=", "broad-winged": "de alas anchas=", "cold": "frío", "creepy": "espeluznante=", "curved": "curvo", "dark": "oscuro", "dark-furred": "de pelaje oscuro=", "delicate": "delicado", "dry-skinned": "de piel seca=", "eight-legged": "de ocho patas=", "fast": "veloz=", "fast-moving": "de movimientos rápidos=", "fat": "gordo", "flexible": "flexible=", "furry": "peludo", "glossy": "lustroso", "gray-skinned": "de piel gris=", "hairy": "peludo", "heavily-built": "corpulento", "heavy": "pesado", "large": "grande=", "lean": "enjuto", "long-bodied": "de cuerpo largo=", "long-haired": "de pelo largo=", "long-legged": "de patas largas=", "muscular": "musculoso", "mysterious": "misterioso", "narrow-bodied": "de cuerpo estrecho=", "odd": "raro", "pink-skinned": "de piel rosada=", "pointy-eared": "de orejas puntiagudas=", "powerful": "poderoso", "quick": "rápido", "red-furred": "de pelaje rojizo=", "reptilian": "reptiliano", "round": "redondo", "scaly": "escamoso", "shadowy": "sombrío", "sharp-beaked": "de pico afilado=", "sharp-eyed": "de mirada aguda=", "sharp-taloned": "de garras afiladas=", "sharp-toothed": "de dientes afilados=", "shiny": "brillante=", "short-haired": "de pelo corto=", "short-snouted": "de hocico corto=", "skittering": "escurridizo", "sleek": "lustroso", "slender": "esbelto", "slimy": "viscoso", "small": "pequeño", "smooth": "liso", "smooth-coated": "de pelaje liso=", "smooth-feathered": "de plumas lisas=", "smooth-skinned": "de piel lisa=", "soft-furred": "de pelaje suave=", "solid": "sólido", "stocky": "fornido", "strange": "extraño", "streamlined": "aerodinámico", "strong": "fuerte=", "strong-jawed": "de mandíbula fuerte=", "sturdy": "robusto", "tall": "alto", "thick-bodied": "de cuerpo grueso=", "thick-boned": "de huesos gruesos=", "thick-furred": "de pelaje espeso=", "thick-skinned": "de piel gruesa=", "thin": "delgado", "thin-legged": "de patas delgadas=", "tough-skinned": "de piel dura=", "unnatural": "antinatural=", "venomous": "venenoso", "well-built": "bien formado", "well-groomed": "bien cuidado", "wild": "salvaje=", "enormous": "enorme=", "bottlenose": "nariz de botella=", "brown": "café=", "huge": "enorme=", "fierce": "feroz=", "girthy": "grueso", "mighty": "poderoso", "hefty": "robusto", "colossal": "colosal=", "humongous": "gigantesco", "black": "negro", "white": "blanco", "grey": "gris=", "gray": "gris="};
/* "large male wolf" / "large wolfboy" -> "lobo macho grande" / "chico lobo grande" */
setup.es.bestia = function (full) {
	const p = String(full || '').trim().split(/\s+/);
	const tipo = setup.es.tipoEs(p.pop());
	let sexo = '';
	if (p.length && /^(male|female)$/.test(p[p.length - 1])) sexo = p.pop() === 'male' ? ' macho' : ' hembra';
	const g = setup.es.nomFem.test(tipo) ? 'f' : 'm';
	const adj = p.map(a => setup.es.bestiaA[a] !== undefined ? setup.es.concordar(setup.es.bestiaA[a], g, 's') : a).join(' ');
	return tipo + sexo + (adj ? ' ' + adj : '');
};
/* artículo para una frase nominal española: "el"/"la" (cap: "El"/"La") */
setup.es.art = function (frase, cap, fem) {
	const f = fem !== undefined ? fem : setup.es.nomFem.test(String(frase));
	const a = f ? 'la' : 'el';
	return (cap ? a[0].toUpperCase() + a.slice(1) : a) + ' ' + frase;
};
/* PNJ genérico actual (después de personselect) con artículo: "la mujer de cuerpo suave", "el matón corpulento" */
setup.es.elPersona = function (cap) {
	const V = State.variables, n = V.NPCList[V.index] || {};
	const p = setup.es.persona(V.description, n.type, 0, V.role, V.pronoun, V.npcadult);
	return setup.es.art(p, cap, setup.es.femPersona(V.role, V.pronoun));
};
setup.es.nombrado = { 'Black Wolf': 'el Lobo Negro', 'Great Hawk': 'el Gran Halcón', 'pale figure': 'la figura pálida', 'Ivory Wraith': 'el Espectro de Marfil' };
/* "el hombre" -> "del hombre", "la mujer" -> "de la mujer", "Robin" -> "de Robin" */
setup.es.de = s => /^el /.test(s) ? 'del ' + s.slice(3) : /^El /.test(s) ? 'Del ' + s.slice(3) : 'de ' + s;
/* "a el hombre" -> "al hombre", "de el lobo" -> "del lobo": las macros imprimen el artículo aparte del texto que las rodea,
   así que la contracción se hace sobre el pasaje ya renderizado (también entre nodos de texto vecinos). */
setup.es.contraer = function (raiz) {
	const w = document.createTreeWalker(raiz, NodeFilter.SHOW_TEXT), ns = []; let n;
	while ((n = w.nextNode())) ns.push(n);
	const c = p => (p.toLowerCase() === 'a' ? p + 'l' : p[0] + 'el');
	for (const t of ns) if (/\b(?:[Aa]|[Dd]e) el\b/.test(t.nodeValue)) t.nodeValue = t.nodeValue.replace(/\b([Aa]|[Dd]e) el\b/g, (_, p) => c(p));
	for (let i = 0; i < ns.length - 1; i++) {
		const a = ns[i], b = ns[i + 1], m = a.nodeValue.match(/(^|[^\wáéíóúñ])([Aa]|[Dd]e) $/);
		if (m && /^el\b/.test(b.nodeValue)) { a.nodeValue = a.nodeValue.slice(0, a.nodeValue.length - m[2].length - 1) + c(m[2]) + ' '; b.nodeValue = b.nodeValue.slice(3); }
	}
};
/* fechas en español: "el 21 de octubre", con día de la semana "domingo 4 de septiembre"; corta "21 oct".
   (reemplaza las versiones inglesas de time.js; Time.monthNames no se toca porque el código lo compara) */
setup.es.MESES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre'];
setup.es.DIAS = ['domingo', 'lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado'];
window.getFormattedDate = function (date, includeWeekday = false) {
	const f = date.day + ' de ' + setup.es.MESES[date.month - 1];
	return includeWeekday ? setup.es.DIAS[date.weekDay - 1] + ' ' + f : 'el ' + f;
};
window.getShortFormattedDate = function (date) {
	return date.day + ' ' + setup.es.MESES[date.month - 1].slice(0, 3);
};
/* ojos en Características ("You have hazel eyes." -> "Tienes los ojos de color avellana."); reemplaza buildEyeDetails de eyes-related.js */
setup.es.colorOjos = { amber: 'ámbar', black: 'negro', 'blue possessed': 'azul poseído', brown: 'café', 'dark blue': 'azul oscuro',
	green: 'verde', grey: 'gris', hazel: 'avellana', 'light blue': 'azul claro', 'light green': 'verde claro', 'light grey': 'gris claro',
	'lime green': 'verde lima', pink: 'rosa', purple: 'morado', red: 'rojo', 'red possessed': 'rojo poseído' };
window.buildEyeDetails = function () {
	const mapa = setup.colours.eyes_map, c = k => { const o = mapa[k]; return o ? (setup.es.colorOjos[o.name] || o.name) : null; };
	const lista = (a, b) => [...new Set([a, b].filter(Boolean))].join(' y ');
	const lentes = V.makeup.eyelenses;
	const ojos = lista(c(V.leftEyeColour), c(V.rightEyeColour));
	if (lentes.right !== 0 || lentes.left !== 0) {
		const l = lista(typeof lentes.left === 'string' ? c(lentes.left) : null, typeof lentes.right === 'string' ? c(lentes.right) : null);
		return 'Llevas lentes de contacto' + (l ? ' de color ' + l : '') + ' sobre tus ojos' + (ojos ? ' de color ' + ojos : '') + '.';
	}
	return ojos ? 'Tienes los ojos de color ' + ojos + '.' : 'Tienes ojos.';
};
/* <<npcUndressText npc parte self modo>> en español. modo: (nada) infinitivo "levantarle la camisa" (menú, "Intentas ...",
   "empieza a ..."), self = "se levanta la camisa" (el PNJ lo hace solo), "tu" = "le levantas la camisa" (tú se lo haces) */
setup.es.accionRopa = { lift: ['levantar', 'se levanta', 'levantas'], pull: ['bajar', 'se baja', 'bajas'], unbutton: ['desabotonar', 'se desabotona', 'desabotonas'],
	unzip: ['bajar el cierre de', 'se baja el cierre de', 'bajas el cierre de'], aside: ['hacer a un lado', 'se hace a un lado', 'haces a un lado'],
	open: ['abrir', 'se abre', 'abres'], undo: ['desatar', 'se desata', 'desatas'], unwrap: ['desenvolver', 'se desenvuelve', 'desenvuelves'],
	remove: ['quitar', 'se quita', 'quitas'] };
setup.es.desvestir = function (npc, part, self, modo) {
	if (!npc || !npc.clothes) return '';
	const set = setup.npcClothesSets.find(i => i.name === npc.clothes.set);
	let accion, nombre;
	if (part === 'both' || !part) { accion = 'remove'; nombre = set ? set.desc : ''; }
	else { accion = set && set.clothes[part] ? set.clothes[part].action : 'remove'; nombre = npc.clothes[part] ? npc.clothes[part].name : ''; }
	const d = setup.es.datoPrenda(nombre);
	const art = d.n === 'p' ? (d.g === 'f' ? 'las ' : 'los ') : (d.g === 'f' ? 'la ' : 'el ');
	const A = setup.es.accionRopa[accion] || setup.es.accionRopa.remove;
	// conjunto "camisa y pantalones": cada prenda con su artículo ("la camisa y los pantalones")
	const artDe = p => { const x = setup.es.datoPrenda(p); if (x.txt !== p) return x.n === 'p' ? (x.g === 'f' ? 'las ' : 'los ') : (x.g === 'f' ? 'la ' : 'el ');
		const w = p.split(' ')[0]; return /s$/.test(w) ? (/as$/.test(w) ? 'las ' : 'los ') : (/a$/.test(w) ? 'la ' : 'el '); };
	const obj = / y /.test(d.txt) ? d.txt.split(' y ').map(p => artDe(p) + p).join(' y ') : (art + d.txt);
	const pegar = (v, o) => v + ' ' + o;   // " de el " -> " del " se arregla al final
	if (self) return pegar(A[1], obj).replace(' de el ', ' del ');
	if (modo === 'tu') return ('le ' + pegar(A[2], obj)).replace(' de el ', ' del ');
	const p = A[0].split(' ');   // clítico pegado al infinitivo: "levantarle", "bajarle el cierre de"
	p[0] += 'le';
	return (p.join(' ') + ' ' + obj).replace(' de el ', ' del ');
};
setup.es.etiquetaDesvestir = function (npc, part) {
	const t = setup.es.desvestir(npc, part, false);
	return (V.consensual !== 1 ? 'Intentar ' : '') + t;
};

/* color de maquillaje en el espejo: "labial color rojo", "rímel color café (a prueba de agua)" */
setup.es.coloresMaq = {"red": "rojo", "ebony": "ébano", "jet black": "negro azabache", "black": "negro", "blond": "rubio", "soft blond": "rubio suave", "platinum blond": "rubio platino", "golden": "dorado", "ashy blond": "rubio cenizo", "strawberry blond": "rubio fresa", "dark brown": "castaño oscuro", "brown": "castaño", "copper brown": "castaño cobrizo", "soft brown": "castaño suave", "light brown": "castaño claro", "burnt orange": "naranja quemado", "ginger": "pelirrojo", "blood orange": "naranja sangre", "blue": "azul", "deep blue": "azul profundo", "neon blue": "azul neón", "frost blue": "azul escarcha", "green": "verde", "dark lime": "lima oscuro", "toxic green": "verde tóxico", "teal": "verde azulado", "aquamarine": "aguamarina", "pink": "rosa", "bright pink": "rosa brillante", "hot pink": "rosa intenso", "soft pink": "rosa suave", "rose gold": "oro rosa", "crimson": "carmesí", "wine": "vino", "purple": "morado", "medium purple": "morado medio", "bright purple": "morado brillante", "grey": "gris", "white": "blanco", "snow white": "blanco nieve", "rosy pink": "rosa rosado", "light pink": "rosa claro", "light green": "verde claro", "lime": "lima", "light blue": "azul claro", "orange": "naranja", "yellow": "amarillo", "dark red": "rojo oscuro", "silver": "plateado", "plain": "liso"};
setup.es.colorMaq = function (c) { const s = String(c).toLowerCase(); const w = s.match(/^(.+?) \(waterproof\)$/); const base = w ? w[1] : s; const t = (base === 'brown' ? 'café' : base === 'light brown' ? 'café claro' : setup.es.coloresMaq[base]) || base; return t + (w ? ' (a prueba de agua)' : ''); };

setup.es.peneNpc = function (t) {
	const s = String(t || '').toLowerCase().trim(); if (!s) return null;
	const T = { tiny: 'diminuto', small: 'pequeño', normal: '', average: '', large: 'grande', big: 'grande', huge: 'enorme', immense: 'inmenso', massive: 'masivo', gigantic: 'gigantesco', enormous: 'enorme', thick: 'grueso', long: 'largo' };
	const strap = /strap-on/.test(s);
	const m = strap ? s.match(/^((?:\w+ )*?)strap-on(?: ([\w ]+))?$/) : s.match(/^((?:\w+ )*?)(cock|penis|dick|shaft|member)$/);
	if (!m) return null;
	const resto = strap ? (m[2] || '') : '';
	const extra = (/knotted/.test(resto) ? ' con nudo' : '') + (/beaded/.test(resto) ? ' de bolitas' : '') + (/horse/.test(resto) ? ' de caballo' : '');
	const adjs = (m[1] || '').trim().split(/\s+/).filter(Boolean);
	const tam = adjs.map(a => T[a]).filter(x => x !== undefined && x !== '');
	const col = adjs.filter(a => T[a] === undefined).map(a => (setup.es.coloresMaq && setup.es.coloresMaq[a]) || a);
	return { txt: (strap ? 'strap-on' : 'pene') + (col.length ? ' ' + col.join(' ') : '') + (tam.length ? ' ' + tam.join(' ') : '') + (strap ? extra : ''), g: 'm', n: 's' };
};
/* <<number x>> en español: 0-99 con palabras ("cuarenta y dos"), el resto con cifras (como el original) */
setup.es.numero = function (x) {
	if (x <= -100 || x >= 100 || Math.floor(x) !== x) return '' + x;
	if (x < 0) return 'menos ' + setup.es.numero(-x);
	const U = ['cero', 'uno', 'dos', 'tres', 'cuatro', 'cinco', 'seis', 'siete', 'ocho', 'nueve', 'diez', 'once', 'doce', 'trece', 'catorce',
		'quince', 'dieciséis', 'diecisiete', 'dieciocho', 'diecinueve', 'veinte', 'veintiuno', 'veintidós', 'veintitrés', 'veinticuatro',
		'veinticinco', 'veintiséis', 'veintisiete', 'veintiocho', 'veintinueve'];
	if (x < 30) return U[x];
	const D = ['', '', '', 'treinta', 'cuarenta', 'cincuenta', 'sesenta', 'setenta', 'ochenta', 'noventa'];
	return D[Math.floor(x / 10)] + (x % 10 ? ' y ' + U[x % 10] : '');
};
/* <<insufficientStat stat tarea color custom>> en español: "No eres lo suficientemente promiscua para aceptar semejante oferta." */
setup.es.tareas = {
	"to 'distract' the <<beasttype 1>>": "para 'distraer' a <<el>> <<beasttype 1>>", "to \\'negotiate\\'": "para 'negociar'", "to 'negotiate'": "para 'negociar'",
	"to accept": "para aceptar", "to accept <<his>> offer": "para aceptar su oferta", "to accept su offer": "para aceptar su oferta",
	"to accept such a demand": "para aceptar semejante exigencia", "to accept such a request": "para aceptar semejante petición",
	"to accept such a thing": "para aceptar algo así", "to accept such an offer": "para aceptar semejante oferta", "to accept the deal": "para aceptar el trato",
	"to act like a dog": "para actuar como perro", "to agree": "para aceptar", "to agree to such an offer": "para aceptar semejante oferta",
	"to allow it": "para permitirlo", "to allow such a thing": "para permitir algo así", "to allow this to continue": "para dejar que esto continúe",
	"to approach": "para acercarte", "to ask to see Gwylan's tail": "para pedirle a Gwylan que te enseñe la cola",
	"to be allowed on the spire": "para que te dejen subir a la aguja", "to be in the spire": "para estar en la aguja",
	"to be noticed": "para llamar la atención", "to be worthy": "para ser dign<<po>>", "to break script": "para salirte del guion",
	"to cause a fuss": "para armar un escándalo", "to continue": "para continuar", "to continue eating, now that you know what's in it": "para seguir comiendo ahora que sabes lo que tiene",
	"to do as you were told": "para hacer lo que te dijeron", "to do such a humiliating thing": "para hacer algo tan humillante",
	"to do such a thing": "para hacer algo así", "to do that": "para hacer eso", "to do this": "para hacer esto", "to eat like a pet": "para comer como mascota",
	"to engage in such lewd activities": "para participar en actividades tan obscenas", "to expose your dick to the shopkeeper": "para enseñarle la verga al tendero",
	"to expose your tits to the shopkeeper": "para enseñarle las tetas al tendero", "to expose yourself to a stranger": "para exhibirte ante un desconocido",
	"to flaunt your body parts at them": "para presumirles tu cuerpo", "to flaunt your nudity": "para presumir tu desnudez",
	"to flaunt your nudity at them": "para presumirles tu desnudez", "to fly exposed towards the town or farmlands": "para volar así de expuest<<po>> hacia la ciudad o las granjas",
	"to fully expose yourself here": "para exponerte por completo aquí", "to get a head start on 'cleaning' the <<personsimple>>": "para adelantarte a 'limpiar' a <<el>> <<personsimple>>",
	"to get a head start on 'cleaning' the remaining <<beastsplural>>": "para adelantarte a 'limpiar' a los <<beastsplural>> que quedan",
	"to get a head start on 'cleaning' the second <<beasttype>>": "para adelantarte a 'limpiar' al segundo <<beasttype>>",
	"to give a \\'reward\\'": "para dar una 'recompensa'", "to give a 'reward'": "para dar una 'recompensa'", "to give them a kiss in thanks": "para darles un beso en agradecimiento",
	"to go further": "para ir más lejos", "to go in topless": "para entrar sin nada arriba", "to go out naked": "para salir desnud<<po>>",
	"to goad the <<beastsplural>>": "para provocar a los <<beastsplural>>", "to keep standing around in such an exposed state": "para seguir aquí parad<<po>> tan expuest<<po>>",
	"to lean into it": "para dejarte llevar", "to leave the water in such an exposed state": "para salir del agua tan expuest<<po>>",
	"to let <<him>> go further": "para dejar que vaya más lejos", "to let <<him>> walk you like a dog": "para dejar que te pasee como a un perro",
	"to let Mason strip you": "para dejar que Mason te desvista", "to let them": "para dejarlos", "to let yourself be recorded with a sex machine": "para dejar que te graben con una máquina sexual",
	"to make arrangements": "para hacer arreglos", "to make something more imaginative": "para preparar algo más creativo", "to masturbate while watching": "para masturbarte mientras miras",
	"to mount <<him>>": "para montarte encima", "to offer anything": "para ofrecer nada", "to offer to use the bait on yourself instead": "para ofrecerte a usar el cebo en ti mism<<po>>",
	"to pose nude": "para posar desnud<<po>>", "to press further": "para insistir más", "to pull Sydney onto the bed": "para jalar a Sydney a la cama",
	"to release the cord": "para soltar el cordón", "to request intercourse": "para pedir sexo", "to request oral": "para pedir sexo oral",
	"to scan your <<chestsimple>>": "para que escaneen tu <<chestsimple>>", "to scan your <<genitals 2>>": "para que escaneen tus <<genitals 2>>",
	"to seduce them": "para seducirlos", "to sell your virginity": "para vender tu virginidad", "to service Gwylan's <<npcGenitals 0>>": "para atender <<npcGenitals 0>> de Gwylan",
	"to show anything": "para enseñar nada", "to show more": "para enseñar más", "to show your appreciation": "para mostrar tu agradecimiento", "to stay": "para quedarte",
	"to stay on all fours while following <<him>>": "para seguir en cuatro patas detrás de esa persona", "to strip and flaunt your nudity": "para desnudarte y presumir tu desnudez",
	"to strip completely naked": "para desnudarte por completo", "to strip first": "para desnudarte primero", "to strip naked and join <<him>>": "para desnudarte y acompañarl<<o>>",
	"to suggest anything else": "para sugerir otra cosa", "to take <<him>> up on it": "para aceptarle la propuesta", "to take Gwylan's penis into your mouth": "para meterte el pene de Gwylan en la boca",
	"to take advantage": "para aprovecharte", "to take advantage of the position": "para aprovechar la posición", "to take advantage of your position": "para aprovechar tu posición",
	"to take it further": "para llevarlo más lejos", "to take the class while exposed": "para tomar la clase así de expuest<<po>>", "to take things any further": "para llevar las cosas más lejos",
	"to take things further": "para llevar las cosas más lejos", "to take up <<his>> offer": "para aceptar su oferta", "to take up su offer": "para aceptar su oferta",
	"to take up any of the offers": "para aceptar cualquiera de las ofertas", "to take up such an action": "para hacer algo así", "to take up such an alternative!": "para aceptar semejante alternativa!",
	"to take up such an offer": "para aceptar semejante oferta", "to take up such an offer, but you're afraid they'll hurt you if you refuse": "para aceptar semejante oferta, pero temes que te lastimen si te niegas",
	"to take up the flirt and fuck show": "para aceptar el show de coqueteo y cogida", "to take up the gangbang show": "para aceptar el show de gangbang", "to take up the pig show": "para aceptar el show con el cerdo",
	"to take up the scandalous offer": "para aceptar la oferta escandalosa", "to take up the swarm show": "para aceptar el show del enjambre", "to touch Gwylan's tail": "para tocarle la cola a Gwylan",
	"to try mounting <<him>> again": "para intentar montarte de nuevo", "to undress here": "para desvestirte aquí", "to undress in front of Morgan": "para desvestirte frente a Morgan",
	"to undress, given it would expose your breasts": "para desvestirte, ya que dejarías los pechos al descubierto", "to undress, given it would expose your lack of underwear": "para desvestirte, ya que se vería que no traes ropa interior",
	"to undress, given what you are wearing on your crotch": "para desvestirte, por lo que llevas en la entrepierna", "to use your foot to pleasure Gwylan under the water": "para complacer a Gwylan con el pie bajo el agua",
	"to walk over into the light of the campfire in such an exposed state": "para caminar hasta la luz de la fogata así de expuest<<po>>", "to walk to the campfire party in such an exposed state": "para ir a la fiesta de la fogata así de expuest<<po>>",
	"to wear the babydoll": "para ponerte el babydoll", "to willingly beg like a dog": "para rogar como perro por voluntad propia", "to willingly have sex with someone in public": "para tener sexo con alguien en público por voluntad propia",
	"to willingly risk exposing that part of yourself in a public place": "para arriesgarte a mostrar esa parte en un lugar público", "to willingly risk exposing yourself in a public place": "para arriesgarte a exhibirte en un lugar público",
	"to work at the gloryholes": "para trabajar en los gloryholes", "to work in medical": "para trabajar en el área médica", "to write anything": "para escribir nada",
};
setup.es.insuf = function (stat, tarea, custom) {
	const g = (V.player.gender === 'f' || (V.player.gender === 'h' && V.player.gender_appearance === 'f')) ? 'a' : 'o', f = g === 'a';
	const S = { promiscuity: 'lo suficientemente promiscu' + g, exhibitionism: 'lo suficientemente exhibicionista', deviancy: 'lo suficientemente desviad' + g,
		purity: 'lo suficientemente pur' + g, beauty: 'lo suficientemente bell' + g, physique: 'lo suficientemente fuerte', willpower: 'de voluntad lo suficientemente fuerte',
		awareness: 'lo suficientemente consciente', skulduggery: (f ? 'una ladrona' : 'un ladrón') + ' lo suficientemente hábil', dancing: (f ? 'una bailarina' : 'un bailarín') + ' lo suficientemente hábil',
		swimming: (f ? 'una nadadora' : 'un nadador') + ' lo suficientemente fuerte', athletics: 'lo suficientemente atlétic' + g, tending: (f ? 'una granjera' : 'un granjero') + ' lo suficientemente hábil',
		housekeeping: 'lo suficientemente hábil en las tareas del hogar', science: 'lo suficientemente instruid' + g + ' en ciencias', maths: 'lo suficientemente instruid' + g + ' en matemáticas',
		english: 'lo suficientemente instruid' + g + ' en inglés', history: 'lo suficientemente instruid' + g + ' en historia', submissive: 'lo suficientemente desafiante', trust: 'de suficiente confianza' };
	const C = { 'beautiful, alluring, or skilled': 'bell' + g + ', atractiv' + g + ' o hábil', 'exhibitionistic or desperate': 'exhibicionista ni estás tan desesperad' + g,
		'pious or graceful': 'devot' + g + ' ni elegante', 'promiscuous or defiant': 'promiscu' + g + ' ni desafiante', 'promiscuous or deviant': 'promiscu' + g + ' ni desviad' + g,
		'promiscuous or exhibitionistic': 'promiscu' + g + ' ni exhibicionista', sadistic: 'sádic' + g };
	const parte = stat === 'custom' ? 'lo suficientemente ' + (C[custom] || custom) : (S[stat] || 'lo suficientemente lasciv' + g);
	let t = setup.es.tareas[tarea] || tarea;
	return 'No eres ' + parte + ' ' + t + (/[.!?]$/.test(t) ? '' : '.');
};
/* nombre de una prenda en español (sin artículo) para textos armados en JavaScript: "plain panties" -> "calzones lisos" */
setup.es.otrosNombres = { ears: 'orejas', tail: 'cola', wings: 'alas', horns: 'cuernos', halo: 'halo', fangs: 'colmillos', claws: 'garras',
	fur: 'pelaje', feathers: 'plumas', antennae: 'antenas', pubes: 'vello púbico', hair: 'cabello', eyes: 'ojos', skin: 'piel' };
setup.es.nomPrenda = function (n) {
	const k = String(n).toLowerCase();
	const p = setup.es.prendas && setup.es.prendas[k];
	return p ? p[0] : (setup.es.otrosNombres[k] || n);
};
/* <<npcRevealText npc parte modo>> en español (reemplaza el widget inglés que pegaba "revealing <<his>> moistened pussy").
   parte: "upper" | "lower" | "both"; modo: "name" | "desc" | (nada = "su"). Sin punto final, como el original. */
setup.es.revelar = function (npc, part, mod, arousal) {
	if (!npc) return 'revelando';
	const P = t => setup.es.parte(t) || (setup.es.peneNpc && setup.es.peneNpc(t)) || { txt: String(t), g: 'm', n: 's' };
	const art = x => x.n === 'p' ? (x.g === 'f' ? 'las ' : 'los ') : (x.g === 'f' ? 'la ' : 'el ');
	let de = '';
	if (mod === 'name') de = (V.NPCNameList || []).includes(npc.fullDescription) ? npc.fullDescription : (npc.name_known === 1 ? npc.name : setup.es.elNpc(npc, false));
	else if (mod === 'desc') de = setup.es.elNpc(npc, false);
	const pos = x => de ? art(x) + x.txt : (x.n === 'p' ? 'sus ' : 'su ') + x.txt;
	const pecho = () => (npc.pronoun === 'm' || npc.breastsize === 0) ? { txt: 'pecho', g: 'm', n: 's' } : P(npc.breastsdesc);
	const vulva = () => arousal >= 40 ? { txt: 'vagina húmeda', g: 'f', n: 's' } : { txt: 'vagina', g: 'f', n: 's' };
	const cast = c => setup.es.nomPrenda ? setup.es.nomPrenda(c) : c;
	const piezas = []; let extra = '';
	if (part === 'both' || part === 'upper' || !['lower'].includes(part)) if (part !== 'lower') piezas.push(pecho());
	if (part === 'both' || part === 'lower') {
		const chP = npc.chastity && String(npc.chastity.penis || '').includes('chastity');
		const chV = npc.chastity && String(npc.chastity.vagina || '').includes('chastity');
		if (npc.penis !== 'none' && npc.vagina !== 'none') {
			piezas.push(P(npc.penisdesc)); piezas.push(vulva());
			if (chP) extra = ', dentro de un ' + cast(npc.chastity.penis);
		} else if (npc.penis !== 'none') {
			const pe = P(npc.penisdesc); piezas.push(pe);
			if (!String(npc.penisdesc).includes('strap-on')) extra = chP ? ', dentro de un ' + cast(npc.chastity.penis) : ', completamente ' + (pe.g === 'f' ? 'erecta' : 'erecto');
		} else if (npc.vagina !== 'none') {
			piezas.push(vulva());
			if (chV) extra = ' tras un ' + cast(npc.chastity.vagina);
		}
	}
	return ('revelando ' + piezas.map(pos).join(' y ') + (de ? ' de ' + de : '') + extra).replace(/ de el /g, ' del ');
};
/* estado del enemigo en combate (widget stateman): "Ella parece ansiosa", "Ellos parecen calmados".
   Número: _looks ("looks"/"look") que fija el propio widget; género: $pronoun de la persona actual. */
setup.es._plEn = () => State.temporary.looks === 'look';
setup.es._gEn = () => (setup.es._plEn() ? 'm' : (V.pronoun === 'f' ? 'f' : 'm'));
setup.es.parecer = adj => (setup.es._plEn() ? 'parecen ' : 'parece ') + setup.es.concordar(adj, setup.es._gEn(), setup.es._plEn() ? 'p' : 's');
setup.es.estarAdj = adj => (setup.es._plEn() ? 'están ' : 'está ') + setup.es.concordar(adj, setup.es._gEn(), setup.es._plEn() ? 'p' : 's');
setup.es.vp = (s, p) => setup.es._plEn() ? p : s;
/* concordancia con prendas para textos armados en JavaScript (ropa mojada, etc.) */
setup.es.datoPrenda = function (n) {
	const p = setup.es.prendas && setup.es.prendas[String(n).toLowerCase()];
	return p ? { txt: p[0], g: p[1], n: p[2] } : { txt: n, g: 'm', n: /s$/.test(String(n)) ? 'p' : 's' };
};
setup.es.tuPrenda = (n, cap) => { const d = setup.es.datoPrenda(n); return (cap ? (d.n === 'p' ? 'Tus ' : 'Tu ') : (d.n === 'p' ? 'tus ' : 'tu ')) + d.txt; };
setup.es.verboPrenda = (n, sing, plur) => setup.es.datoPrenda(n).n === 'p' ? plur : sing;
setup.es.adjPrenda = (n, adj) => { const d = setup.es.datoPrenda(n); return setup.es.concordar(adj, d.g, d.n); };
setup.es.liquido = t => ({ liquid: 'El líquido', water: 'El agua', 'lake water': 'El agua del lago', seawater: 'El agua de mar', 'sea water': 'El agua de mar', rain: 'La lluvia', slime: 'El limo', goo: 'La sustancia viscosa' })[String(t).toLowerCase()] || ('El ' + t);
/* colores y estados de prendas (ropa.json): '=' al inicio = invariable ("azul lago") */
setup.es.colores = __COLORES__;
setup.es.estados = __ESTADOS__;
setup.es.adjRopa = function (w, g, n) {
	if (!w) return '';
	const t = setup.es.colores[String(w).toLowerCase()] || setup.es.estados[String(w).toLowerCase()];
	if (!t) return w;
	return t[0] === '=' ? t.slice(1) : setup.es.concordar(t, g, n);
};
setup.es.unPrenda = function (nombre) {
	const d = setup.es.datoPrenda(nombre);
	return (d.n === 'p' ? (d.g === 'f' ? 'unas ' : 'unos ') : (d.g === 'f' ? 'una ' : 'un ')) + d.txt;
};
/* <<pushClothingCaption slot>> en español: "una sudadera negra deshilachada" (artículo + prenda + color + estado) */
setup.es.captionPrenda = function (slot) {
	const it = V.worn[slot]; if (!it) return '';
	const d = setup.es.datoPrenda(it.name);
	let integ = '', col = '';
	try { integ = window.integrityWord(it, slot) || ''; } catch (e) {}
	try { col = window.clothesColour(it) || ''; } catch (e) {}
	const word = setup.clothes[slot] && setup.clothes[slot][it.index] && setup.clothes[slot][it.index].word;
	const art = word === 'n' && d.n !== 'p' ? '' : (d.n === 'p' ? (d.g === 'f' ? 'unas ' : 'unos ') : (d.g === 'f' ? 'una ' : 'un '));
	return art + d.txt + (col ? ' ' + setup.es.adjRopa(col, d.g, d.n) : '') + (integ ? ' ' + setup.es.adjRopa(integ, d.g, d.n) : '');
};
/* listas en español: formatList usa "and"/"or" en inglés ("a, b and c"); se traducen a "y"/"o" sin coma de Oxford */
(function () {
	const original = Array.prototype.formatList;
	if (!original) return;
	Object.defineProperty(Array.prototype, 'formatList', {
		configurable: true, writable: true,
		value(options) {
			const o = Object.assign({}, options);
			const c = { and: 'y', or: 'o' }[o.conjunction === undefined ? 'and' : o.conjunction];
			if (c) { o.conjunction = c; o.useOxfordComma = false; }
			// los elementos que son nombres de prendas se muestran en español ("school swimsuit" -> "traje de baño escolar")
			const lista = this.map(x => typeof x === 'string' && setup.es.nomPrenda ? setup.es.nomPrenda(x) : x);
			return original.call(lista, o);
		},
	});
})();
/* título del PNJ en el panel Social ("The orphan" -> "el huérfano" / "la huérfana"). [masc, fem] o [palabra, null] si no cambia */
setup.es.titulo = function (npc) {
	const t = String((npc && npc.title) || '');
	const T = {
		'businessperson': ['empresario', 'empresaria'], 'caretaker': ['cuidador', 'cuidadora'], 'brothel owner': ['dueño del burdel', 'dueña del burdel'],
		'dance coach': ['instructor de baile', 'instructora de baile'], 'club owner': ['dueño del club', 'dueña del club'],
		'English teacher': ['maestro de inglés', 'maestra de inglés'], 'hunter': ['cazador', 'cazadora'], 'shopkeeper': ['tendero', 'tendera'],
		'doctor': ['doctor', 'doctora'], 'pious': ['devoto', 'devota'], 'loner': ['solitario', 'solitaria'], 'criminal': ['criminal', 'criminal'],
		'headteacher': ['director', 'directora'], 'swimming teacher': ['maestro de natación', 'maestra de natación'],
		'sewer dweller': ['habitante de las alcantarillas', 'habitante de las alcantarillas'], 'maths teacher': ['maestro de matemáticas', 'maestra de matemáticas'],
		'orphan': ['huérfano', 'huérfana'], 'cafe owner': ['dueño del café', 'dueña del café'], 'science teacher': ['maestro de ciencias', 'maestra de ciencias'],
		'bully': ['bravucón', 'bravucona'], 'history teacher': ['maestro de historia', 'maestra de historia'], 'alpha': ['alfa', 'alfa'],
		'photographer': ['fotógrafo', 'fotógrafa'], 'mayor': ['alcalde', 'alcaldesa'], 'farmer': ['granjero', 'granjera'],
		'farmhand': ['peón de la granja', 'peona de la granja'], 'terror': ['terror', null], 'smuggler': ['contrabandista', 'contrabandista'],
		'faithful': ['fiel', 'fiel'], 'reflection': ['reflejo', null], 'pirate': ['pirata', 'pirata'], 'horror': ['horror', null],
		'MMA coach': ['entrenador de MMA', 'entrenadora de MMA'], 'tolerant': ['tolerante', 'tolerante'], 'crimson hound': ['sabueso carmesí', null],
		'curious': ['curioso', 'curiosa'], 'high elk': ['gran alce', null], 'priest': ['sacerdote', 'sacerdotisa'], 'priestess': ['sacerdotisa', 'sacerdotisa'],
		'scarred': ['marcado', 'marcada'], 'silver fox': ['zorro plateado', null],
	}[t];
	if (!T) return 'The ' + t;   // título desconocido: como el original
	const fem = npc.pronoun === 'f' && T[1] !== null;
	return (fem ? 'la ' : 'el ') + (fem ? T[1] : T[0]);
};
/* miembro del público con cámara ($audiencedesc + $audiencecamera): "la mujer ávida", "el chico ruborizado" */
setup.es.audiencia = function (cap) {
	const V = State.variables;
	const adj = { avid: 'ávid', excited: 'excitad', blushing: 'ruborizad', eager: 'ansios', vigorous: 'vigoros', lusty: 'lujurios' }[V.audiencedesc];
	const nom = { man: ['hombre', 'o', 'el'], woman: ['mujer', 'a', 'la'], boy: ['chico', 'o', 'el'], girl: ['chica', 'a', 'la'] }[V.audiencecamera];
	if (!nom) return (cap ? 'Alguien' : 'alguien') + ' del público';
	const t = nom[2] + ' ' + nom[0] + (adj ? ' ' + adj + nom[1] : '');
	return cap ? t[0].toUpperCase() + t.slice(1) : t;
};
/* concordancia que el combate arma por pedazos: "tu calzones" -> "tus calzones" (prendas en plural y partes del cuerpo),
   "su izquierda mano" -> "su mano izquierda". Se revisa también el corte entre dos nodos de texto ("tu " | "calzones"). */
setup.es.concordarTexto = function (raiz) {
	if (!setup.es._plRe) {
		const nom = new Set(['pantalones', 'calcetines', 'shorts', 'botas', 'medias', 'lentes', 'calzones', 'zapatos', 'tenis', 'zapatillas',
			'leggings', 'sandalias', 'tacones', 'guantes', 'botines', 'anillos', 'pantuflas', 'calentadores', 'calzoncillos', 'pulseras',
			'tirantes', 'jeans', 'mangas', 'bombachos', 'muñequeras', 'patines', 'mitones', 'grilletes', 'orejeras', 'chaparreras',
			'mocasines', 'pompones', 'bóxers', 'pechos', 'senos', 'nalgas', 'piernas', 'manos', 'brazos', 'pies', 'ojos', 'labios', 'dedos',
			'muslos', 'caderas', 'hombros', 'mejillas', 'pezones', 'muñecas', 'tobillos', 'rodillas', 'orejas', 'alas', 'garras', 'cuernos', 'testículos']);
		for (const v of Object.values(setup.es.prendas || {})) if (v[2] === 'p') { const w = v[0].split(' ')[0].toLowerCase(); if (/[sx]$/.test(w) && !/^(arnés|paraguas|pequeños|prendas)$/.test(w)) nom.add(w); }
		const alt = [...nom].sort((a, b) => b.length - a.length).join('|');
		setup.es._plRe = new RegExp('(^|[^\\wáéíóúñ])([TtSs]u) (' + alt + ')(?![\\wáéíóúñ])', 'g');
		setup.es._plIni = new RegExp('^(' + alt + ')(?![\\wáéíóúñ])');
		setup.es._ladoRe = /(^|[^\wáéíóúñ])(izquierd|derech)([ao]) (mano|pata|pierna|nalga|mejilla|oreja|rodilla|muñeca|cadera|pie|brazo|muslo|hombro|pezón|pecho|ojo|tobillo|lado|ala|garra)(?![\wáéíóúñ])/g;
	}
	const w = document.createTreeWalker(raiz, NodeFilter.SHOW_TEXT), ns = []; let n;
	while ((n = w.nextNode())) ns.push(n);
	for (const t of ns) {
		let v = t.nodeValue;
		if (/[Tt]us? |[Ss]us? /.test(v)) {
			// posesivo + artículo o pronombre sobrante: "Su el rostro" -> "Su rostro", "Sus ella respiraciones" -> "Sus respiraciones"
			v = v.replace(/(^|[^\wáéíóúñ])([TtSs]us?) (?:el|la|los|las|él|ella|ellos|ellas) (?=[\wáéíóúñ])/g, '$1$2 ');
			v = v.replace(setup.es._plRe, (_, a, p, s) => a + p + 's ' + s);
		}
		if (/izquierd|derech/.test(v)) v = v.replace(setup.es._ladoRe, (_, a, l, g, s) => a + s + ' ' + l + g);
		if (v !== t.nodeValue) t.nodeValue = v;
	}
	for (let i = 0; i < ns.length - 1; i++) {
		// "tu" puede quedar solo en su nodo, sin espacio (lo imprime una macro) y con nodos vacíos antes del sustantivo
		let j = i + 1; while (j < ns.length - 1 && !ns[j].nodeValue.trim()) j++;
		const a = ns[i], m = a.nodeValue.match(/(^|[^\wáéíóúñ])([TtSs]u)(\s*)$/);
		if (m && setup.es._plIni.test(ns[j].nodeValue.trimStart()))
			a.nodeValue = a.nodeValue.slice(0, a.nodeValue.length - m[3].length) + 's' + m[3];
		// "su izquierda " | "mano" (el lado y la parte en nodos distintos) -> "su " | "mano izquierda"
		const l = a.nodeValue.match(/(^|[^\wáéíóúñ])(izquierd|derech)([ao]s?)(\s*)$/);
		if (l && j !== i) {
			const b = ns[j], v = b.nodeValue, ini = v.length - v.trimStart().length;
			const p = v.slice(ini).match(/^(mano|pata|pierna|nalga|mejilla|oreja|rodilla|muñeca|cadera|pie|brazo|muslo|hombro|pezón|pecho|ojo|tobillo|lado|ala|garra)s?(?![\wáéíóúñ])/);
			if (p) {
				a.nodeValue = a.nodeValue.slice(0, a.nodeValue.length - l[2].length - l[3].length - l[4].length) + (l[4] || ' ');
				b.nodeValue = v.slice(0, ini + p[0].length) + ' ' + l[2] + l[3] + v.slice(ini + p[0].length);
			}
		}
	}
	setup.es.articulos(ns);
};
/* artículo que no concuerda con la persona que imprime el juego: "un mujer" -> "una mujer", "el chica" -> "la chica",
   "del mujer" -> "de la mujer", "una hombre" -> "un hombre". También si el artículo y el sustantivo quedan en nodos distintos. */
setup.es.articulos = function (ns) {
	if (!setup.es._art) {   // se compila una sola vez (se llama muchas veces por escena)
		const FEM = 'mujer|chica|muchacha|señora|niña|dama|vaquera|monja|enfermera|policía mujer';
		const MAS = 'hombre|chico|muchacho|señor|niño|caballero|vaquero|monje|enfermero';
		setup.es._art = {
			aFem: { un: 'una', el: 'la', del: 'de la', al: 'a la', Un: 'Una', El: 'La', Del: 'De la', Al: 'A la' },
			aMas: { una: 'un', la: 'el', Una: 'Un', La: 'El' },
			reF: new RegExp('(^|[^\\wáéíóúñ])(un|el|del|al|Un|El|Del|Al) (' + FEM + ')(?![\\wáéíóúñ])', 'g'),
			reM: new RegExp('(^|[^\\wáéíóúñ])(una|la|Una|La) (' + MAS + ')(?![\\wáéíóúñ])', 'g'),
			iniF: new RegExp('^(' + FEM + ')(?![\\wáéíóúñ])'), iniM: new RegExp('^(' + MAS + ')(?![\\wáéíóúñ])'),
			hay: /(?:^|[^\wáéíóúñ])(?:un|el|del|al|una|la|de|a)(?:\s|$)/i,
		};
	}
	const { aFem, aMas, reF, reM, iniF, iniM, hay } = setup.es._art;
	for (const t of ns) {
		let v = t.nodeValue;
		if (!hay.test(v)) continue;
		v = v.replace(reF, (_, a, art, s) => a + aFem[art] + ' ' + s).replace(reM, (_, a, art, s) => a + aMas[art] + ' ' + s);
		// preposición repetida: "la cara del del hombre" -> "la cara del hombre", "a al chico" -> "al chico"
		v = v.replace(/(^|[^\wáéíóúñ])(?:de|del) del(?![\wáéíóúñ])/g, '$1del').replace(/(^|[^\wáéíóúñ])(?:a|al) al(?![\wáéíóúñ])/g, '$1al');
		if (v !== t.nodeValue) t.nodeValue = v;
	}
	for (let i = 0; i < ns.length - 1; i++) {
		let j = i + 1; while (j < ns.length - 1 && !ns[j].nodeValue.trim()) j++;
		const a = ns[i], m = a.nodeValue.match(/(^|[^\wáéíóúñ])(de|del|a|al)(\s*)$/), sig = ns[j].nodeValue.trimStart();
		if (!m || j === i) continue;
		if ((/^de/.test(m[2]) && /^del(?![\wáéíóúñ])/.test(sig)) || (/^a/.test(m[2]) && /^al(?![\wáéíóúñ])/.test(sig)))
			a.nodeValue = a.nodeValue.slice(0, a.nodeValue.length - m[2].length - m[3].length);
	}
	for (let i = 0; i < ns.length - 1; i++) {
		// las macros que no imprimen nada (<<generate2>><<person2>>) dejan nodos vacíos entre el artículo y la persona
		let j = i + 1; while (j < ns.length - 1 && !ns[j].nodeValue.trim()) j++;
		const a = ns[i], sig = ns[j].nodeValue.trimStart();
		// el artículo puede venir solo en su nodo y sin espacio ("Un" que imprime <<pUn>>)
		const m = a.nodeValue.match(/(^|[^\wáéíóúñ])(un|el|del|al|Un|El|Del|Al|una|la|Una|La)(\s*)$/);
		if (!m || j === i) continue;
		const art = m[2];
		let nuevo = null;
		if (aFem[art] && iniF.test(sig)) nuevo = aFem[art];
		else if (aMas[art] && iniM.test(sig)) nuevo = aMas[art];
		if (nuevo) a.nodeValue = a.nodeValue.slice(0, a.nodeValue.length - art.length - m[3].length) + nuevo + m[3];
	}
};
$(document).on(':passagerender', ev => { setup.es.contraer(ev.content); setup.es.concordarTexto(ev.content); });
/* descripción de un PNJ del combate ($NPCList[i]) en español, sin artículo: bestias "lobo macho grande", personas "mujer esbelta" */
setup.es.npcEs = function (n) {
	if (!n) return '';
	const f = String(n.fullDescription || '');
	if (n.name_known === 1 && n.name) return n.name;
	const p = f.trim().split(/\s+/), ult = (p[p.length - 1] || '').toLowerCase();
	if (/^(man|woman|boy|girl)$/.test(ult)) {
		p.pop(); if (p[p.length - 1] === 'plant') p.pop();
		return setup.es.persona(p.join(' '), n.type, 0, n.role, n.pronoun, /^(man|woman)$/.test(ult) ? 1 : 0);
	}
	if (f) return setup.es.bestia(f);
	return setup.es.tipoEs(n.type);
};
setup.es.elNpc = function (n, cap) {
	if (n && n.name_known === 1 && n.name) return n.name;
	const humano = n && /(^|\s)(man|woman|boy|girl)$/.test(String(n.fullDescription || ''));
	return setup.es.art(setup.es.npcEs(n), cap, humano ? setup.es.femPersona(n.role, n.pronoun) : undefined);
};

/* Tentáculos (Widgets Combat Tentacle*): el nombre se arma en inglés ("slimy" + " " + "tendril") y se usa en la lógica
   (fullDesc.includes("metal")), así que NO se cambia el dato: se traduce al mostrarlo. setup.es.tent(_tentacle, cap, prep)
   -> "el zarcillo viscoso" / "la raíz musgosa" / "su tentáculo pálido" (abominación); prep "de" o "a" contrae del/al. */
setup.es.TENT_N = { tentacle: ['tentáculo', 'm'], tendril: ['zarcillo', 'm'], root: ['raíz', 'f'], shoot: ['brote', 'm'],
	vine: ['enredadera', 'f'], machine: ['máquina', 'f'], tentacles: ['tentáculo', 'm'] };
setup.es.TENT_A = { blooming: ['florecido', 'florecida'], blossoming: ['floreciente'], bulbous: ['bulboso', 'bulbosa'],
	bumpy: ['rugoso', 'rugosa'], burnt: ['quemado', 'quemada'], climbing: ['trepador', 'trepadora'], cloudy: ['turbio', 'turbia'],
	convulsing: ['convulso', 'convulsa'], crumbling: ['desmoronado', 'desmoronada'], damp: ['húmedo', 'húmeda'],
	desiccated: ['reseco', 'reseca'], ethereal: ['etéreo', 'etérea'], flowering: ['florido', 'florida'], ghostly: ['fantasmal'],
	glowing: ['brillante'], grassy: ['herboso', 'herbosa'], gyrating: ['giratorio', 'giratoria'], incandescent: ['incandescente'],
	iridescent: ['iridiscente'], jagged: ['dentado', 'dentada'], jerking: ['espasmódico', 'espasmódica'], jolting: ['trepidante'],
	labelled: ['etiquetado', 'etiquetada'], large: ['grande'], leafy: ['frondoso', 'frondosa'], leaking: ['goteante'],
	manic: ['frenético', 'frenética'], moist: ['húmedo', 'húmeda'], mossy: ['musgoso', 'musgosa'], narrow: ['estrecho', 'estrecha'],
	pistil: ['con pistilo'], plated: ['chapado', 'chapada'], quivering: ['tembloroso', 'temblorosa'], rough: ['áspero', 'áspera'],
	rusted: ['oxidado', 'oxidada'], sapling: ['joven'], searing: ['abrasador', 'abrasadora'], shiny: ['reluciente'],
	shivering: ['tiritante'], shuddering: ['estremecido', 'estremecida'], slick: ['resbaloso', 'resbalosa'], slimy: ['viscoso', 'viscosa'],
	sodden: ['empapado', 'empapada'], sparking: ['chispeante'], spined: ['espinoso', 'espinosa'], sprouting: ['naciente'],
	squishy: ['blando', 'blanda'], stainless: ['inoxidable'], sticky: ['pegajoso', 'pegajosa'], 'strange-flowering': ['de flores extrañas'],
	stunted: ['atrofiado', 'atrofiada'], thick: ['grueso', 'gruesa'], thin: ['delgado', 'delgada'], thorny: ['espinoso', 'espinosa'],
	throbbing: ['palpitante'], translucent: ['translúcido', 'translúcida'], twitching: ['crispado', 'crispada'], undulating: ['ondulante'],
	wilting: ['marchito', 'marchita'], wired: ['cableado', 'cableada'], witchblooming: ['de flor de bruja'], wooden: ['de madera'],
	metal: ['metálico', 'metálica'], pale: ['pálido', 'pálida'], tainted: ['corrupto', 'corrupta'] };
setup.es.tentNom = function (t) {
	const full = String((t && (t.fullDesc || t)) || '');
	const tipo = String((t && t.type) || full.split(' ').pop()).toLowerCase();
	const N = setup.es.TENT_N[tipo] || [tipo, 'm'];
	const adj = full.split(' ').slice(0, -1).map(w => { const a = setup.es.TENT_A[w.toLowerCase()]; return a ? (N[1] === 'f' && a[1] ? a[1] : a[0]) : w; });
	return [N[0]].concat(adj).join(' ');
};
setup.es.tent = function (t, cap, prep) {
	const tipo = String((t && t.type) || '').toLowerCase(), fem = (setup.es.TENT_N[tipo] || [0, 'm'])[1] === 'f';
	let art;
	if (V.abomination === 1) art = (prep ? prep + ' ' : '') + 'su';
	else if (prep === 'de') art = fem ? 'de la' : 'del';
	else if (prep === 'a') art = fem ? 'a la' : 'al';
	else art = fem ? 'la' : 'el';
	const s = art + ' ' + setup.es.tentNom(t);
	return cap ? s.charAt(0).toUpperCase() + s.slice(1) : s;
};
setup.es.tentPlural = function (tipo, n) {
	const N = (setup.es.TENT_N[String(tipo).toLowerCase()] || [String(tipo)])[0];
	return n === 1 ? N : (N === 'raíz' ? 'raíces' : N + 's');
};

/* 18/11: manos y genitales del jugador al cubrirse (Widgets Effects Hands) */
setup.es.manos = function (h) {
	return ({ "hands": "las manos", "hand": "la mano", "both hands": "ambas manos", "left hand": "la mano izquierda", "right hand": "la mano derecha" })[h] || h;
};
setup.es.genital = function (g) {
	const m = { "pussy": "vagina", "penis": "pene", "vagina": "vagina", "genitals": "entrepierna" };
	if (m[g]) return m[g];
	return setup.es.nomPrenda ? setup.es.nomPrenda(g) : g;
};

/* 18/11: descripciones del cuerpo de los PNJ guardadas en inglés (penisdesc, breastsdesc, breastdesc) traducidas AL MOSTRARLAS.
   El dato sigue en inglés porque la lógica del juego lo compara (includes("strap-on")...). */
setup.es.DESC_A = { tiny: 'diminuto', pathetic: 'patético', little: 'pequeñito', small: 'pequeño', mini: 'pequeñito', micro: 'diminuto', thick: 'grueso', hefty: 'robusto',
	big: 'grande', large: 'grande', veiny: 'venoso', meaty: 'carnoso', massive: 'enorme', huge: 'enorme', humongous: 'descomunal', immense: 'inmenso',
	gigantic: 'gigantesco', enormous: 'enorme', budding: 'incipiente', pert: 'firme', modest: 'modesto', full: 'lleno', ample: 'amplio', average: '', normal: '',
	floppy: 'flexible', transparent: 'transparente', sparkly: 'brillante', stiff: 'duro', slick: 'húmedo', muscular: 'musculoso', toned: 'tonificado',
	clothed: 'cubierto', erect: 'erecto', hard: 'duro', flaccid: 'flácido', soft: 'blando', long: 'largo', fat: 'gordo', smooth: 'liso', studded: 'con tachuelas',
	knotted: 'con nudo', beaded: 'de bolitas', fleshy: 'color carne' };
setup.es.DESC_N = { cock: ['pene', 'm', 's'], penis: ['pene', 'm', 's'], dick: ['pene', 'm', 's'], shaft: ['miembro', 'm', 's'], member: ['miembro', 'm', 's'],
	breasts: ['pechos', 'm', 'p'], breast: ['pecho', 'm', 's'], nipples: ['pezones', 'm', 'p'], nipple: ['pezón', 'm', 's'], chest: ['pecho', 'm', 's'],
	pussy: ['vagina', 'f', 's'], vagina: ['vagina', 'f', 's'], dildo: ['dildo', 'm', 's'], tentacle: ['tentáculo', 'm', 's'] };
setup.es._descConc = function (a, g, n) {
	if (/^(con|de|color) /.test(a)) return a;
	if (setup.es.concordar) return setup.es.concordar(a, g, n);
	let x = a; if (g === 'f') x = x.replace(/o$/, 'a'); if (n === 'p') x = /[aeiouáéó]$/.test(x) ? x + 's' : x + 'es'; return x;
};
setup.es.desc = function (t) {
	if (t === undefined || t === null || t === 0 || t === '') return '';
	const s = String(t).toLowerCase().trim().replace(/\s+/g, ' ');
	const tipoDildo = { 'horse cock': 'en forma de verga de caballo', 'knotted cock': 'con nudo', 'dolphin cock': 'en forma de verga de delfín', 'studded cock': 'con tachuelas',
		'beaded dildo': 'de bolitas', 'fist dildo': 'en forma de puño', tentacle: 'en forma de tentáculo', dildo: '', penis: '', cock: '' };
	const col = c => (setup.es.coloresMaq && setup.es.coloresMaq[c]) || setup.es.DESC_A[c] || c;
	const m = s.match(/^(.*?)\s*strap-on\s*(.*)$/);
	if (m) {
		const ws = m[1].split(' ').filter(Boolean); const tam = [], cols = [];
		for (let i = 0; i < ws.length; i++) {
			const dos = ws[i] + ' ' + (ws[i + 1] || '');
			if (setup.es.coloresMaq && setup.es.coloresMaq[dos]) { cols.push(setup.es.coloresMaq[dos]); i++; continue; }
			const a = setup.es.DESC_A[ws[i]];
			if (a !== undefined && ws[i] !== 'fleshy' && !(setup.es.coloresMaq && setup.es.coloresMaq[ws[i]])) { if (a) tam.push(a); } else cols.push(col(ws[i]));
		}
		const tipo = tipoDildo[m[2]] !== undefined ? tipoDildo[m[2]] : '';
		return ['strap-on', cols.join(' '), tam.join(' '), tipo].filter(Boolean).join(' ');
	}
	const ws = s.split(' ');
	let k = ws.length - 1;
	const nom = setup.es.DESC_N[ws[k]];
	if (!nom) { const p = setup.es.parte && setup.es.parte(s); return p ? p.txt : String(t); }
	const [es, g, n] = nom; const adj = [];
	for (let i = 0; i < k; i++) {
		const a = setup.es.DESC_A[ws[i]];
		if (a === undefined) { const p = setup.es.parte && setup.es.parte(s); return p ? p.txt : String(t); }
		if (a) adj.push(setup.es._descConc(a, g, n));
	}
	adj.sort((x, y) => /^cubiert/.test(x) - /^cubiert/.test(y));
	return es + (adj.length ? ' ' + adj.join(' ') : '');
};

/* 18/11: <<pluralise n "day">> devolvía la palabra en inglés ("days"). Se envuelve para devolverla en español
   (singular/plural según n). Palabras que no están en la tabla: comportamiento original. */
setup.es.PLURAL = { child: ['niño', 'niños'], egg: ['huevo', 'huevos'], day: ['día', 'días'], lurker: ['acechador', 'acechadores'],
	parasite: ['parásito', 'parásitos'], piece: ['pieza', 'piezas'], bottle: ['botella', 'botellas'], baby: ['bebé', 'bebés'],
	slime: ['limo', 'limos'], brat: ['mocoso', 'mocosos'], is: ['es', 'son'], 'stored load': ['carga guardada', 'cargas guardadas'],
	antique: ['antigüedad', 'antigüedades'], hour: ['hora', 'horas'], sample: ['muestra', 'muestras'], vrelcoin: ['VrelCoin', 'VrelCoins'],
	'egg has': ['huevo ha', 'huevos han'], stick: ['palo', 'palos'], coin: ['moneda', 'monedas'], painting: ['pintura', 'pinturas'],
	"it's": ['es', 'son'], leaf: ['hoja', 'hojas'], feather: ['pluma', 'plumas'], phial: ['frasco', 'frascos'], bag: ['bolsa', 'bolsas'],
	ear: ['oreja', 'orejas'], 'creature in the cage': ['criatura en la jaula', 'criaturas en la jaula'], penis: ['pene', 'penes'],
	object: ['objeto', 'objetos'], time: ['vez', 'veces'], feat: ['hazaña', 'hazañas'], insight: ['revelación', 'revelaciones'],
	stimulant: ['estimulante', 'estimulantes'], bed: ['cama', 'camas'], plot: ['parcela', 'parcelas'], field: ['campo', 'campos'],
	recipe: ['receta', 'recetas'], 'it has': ['ha', 'han'], it: ['lo', 'los'], dog: ['perro', 'perros'], person: ['persona', 'personas'],
	week: ['semana', 'semanas'], minute: ['minuto', 'minutos'], second: ['segundo', 'segundos'], month: ['mes', 'meses'],
	year: ['año', 'años'], night: ['noche', 'noches'], pound: ['libra', 'libras'], flower: ['flor', 'flores'], seed: ['semilla', 'semillas'],
	gift: ['regalo', 'regalos'], toy: ['juguete', 'juguetes'], tentacle: ['tentáculo', 'tentáculos'], wolf: ['lobo', 'lobos'],
	pup: ['cachorro', 'cachorros'], kitten: ['gatito', 'gatitos'], chick: ['pollito', 'pollitos'], student: ['estudiante', 'estudiantes'],
	orphan: ['huérfano', 'huérfanos'], pursuer: ['perseguidor', 'perseguidores'], customer: ['cliente', 'clientes'], item: ['objeto', 'objetos'], point: ['punto', 'puntos'] };
(function () {
	try {
		const orig = pluralise;
		const nuevo = function (count, singular, plural) {
			let n; try { n = Wikifier.getValue(count); } catch (e) { n = count; }
			const k = String(singular || '').toLowerCase();
			const t = setup.es.PLURAL[k];
			if (!t || !Number.isFinite(n)) return orig.apply(this, arguments);
			let w = (Math.abs(n) === 1) ? t[0] : t[1];
			if (/^[A-Z]/.test(String(singular))) w = w[0].toUpperCase() + w.slice(1);
			return w;
		};
		pluralise = nuevo; window.pluralise = nuevo;
		if (Macro.has('pluralise')) Macro.delete('pluralise');
		DefineMacroS('pluralise', nuevo);
	} catch (e) { console.warn('pluralise es:', e); }
})();

/* 18/11: apodos que los PNJ le dicen al jugador (<<pcpetname>>), armados en inglés: "my insufferable little brat".
   @ = o/a según el género (aparente) del jugador. [masc, fem] = palabra distinta por género. */
setup.es.APODO_N = { boy: 'chico', girl: 'chica', doll: 'muñeca', sunshine: 'solecito', princess: 'princesa', prince: 'príncipe', brat: 'mocos@',
	cunt: 'zorra', dick: 'cabrón', kitten: 'gatit@', pussy: 'gatita', puppy: 'cachorrit@', pup: 'cachorr@', cowboy: 'vaquero', cowgirl: 'vaquera',
	nestling: 'polluelo', cygnet: 'cisnecito', kit: 'zorrito', vixen: 'zorrita', angel: 'ángel', cherub: 'querubín', demon: 'demonio', succubus: 'súcubo',
	incubus: 'íncubo', pet: 'mascota', toy: 'juguete', slave: 'esclav@', 'show off': 'presumid@', flaunty: 'exhibicionista', nymph: 'ninfa', slut: 'zorra',
	tramp: 'vagabund@', whore: 'puta', fuckdoll: 'muñeca sexual', fucktoy: 'juguete sexual', thief: ['ladrón', 'ladrona'], graverobber: ['saqueador de tumbas', 'saqueadora de tumbas'],
	manifestation: 'manifestación', reflection: 'reflejo', body: 'cuerpo', lifebearer: 'portadora de vida', trespasser: 'intrus@', betrayer: ['traidor', 'traidora'],
	footstool: 'escabel', vulture: 'buitre', forsaker: ['desertor', 'desertora'], scion: 'vástago', twig: 'ramita', seedbed: 'semillero', accomplice: 'cómplice',
	'angel eyes': 'ojos de ángel', 'twinkle-top': 'lucerito', birdie: 'pajarito', canary: 'canario', 'bright eyes': 'ojitos brillantes', calf: 'ternerit@', chirp: 'pío',
	dear: 'querid@', dog: 'perr@', foxfire: 'fuego fatuo', hellpup: 'cachorro infernal', kin: 'pariente', kitty: 'gatit@', love: 'amor', dearest: 'queridísim@',
	mutt: 'chucho', paws: 'patitas', pumpkin: 'calabacita', 'rough-tongue': 'lengua áspera', seedling: 'brotecito', sprout: 'retoño', siren: 'sirena', vix: 'zorrita',
	coalwalker: 'caminante de brasas', confessor: ['confesor', 'confesora'], hellion: 'diablill@', imp: 'diablillo', messenger: 'mensajer@', gaoler: 'carceler@',
	oathbreaker: 'perjur@', mutineer: 'amotinad@', serpent: 'serpiente', promise: 'promesa', droplet: 'gotita', memory: 'recuerdo', pearl: 'perla',
	wingless: 'sin alas', shard: 'fragmento' };
setup.es.APODO_F = new Set(['chica', 'muñeca', 'princesa', 'zorra', 'gatita', 'vaquera', 'zorrita', 'mascota', 'ninfa', 'puta', 'muñeca sexual', 'manifestación',
	'portadora de vida', 'ramita', 'patitas', 'calabacita', 'lengua áspera', 'sirena', 'serpiente', 'promesa', 'gotita', 'perla', 'ladrona', 'saqueadora de tumbas',
	'traidora', 'desertora', 'confesora']);
setup.es.apodo = function (t) {
	const s = String(t == null ? '' : t); let r = s.toLowerCase().trim();
	const pf = (V.player && V.player.gender_appearance === 'f');
	const pre = [];
	const ANTES = ['my', 'insufferable', 'little', 'bad', 'naughty', 'good', 'wretched', 'baleful', 'cruel', 'fallen', 'fluttering', 'dear'];
	for (;;) { const w = ANTES.find(a => r.startsWith(a + ' ') && setup.es.APODO_N[r.slice(a.length + 1)] !== undefined || r.startsWith(a + ' ') && ANTES.some(b => r.slice(a.length + 1).startsWith(b + ' '))); if (!w) break; pre.push(w); r = r.slice(w.length + 1); }
	let n = setup.es.APODO_N[r];
	if (n === undefined) return s;
	if (Array.isArray(n)) n = pf ? n[1] : n[0];
	const usaJ = n.includes('@');
	n = n.replace(/@/g, pf ? 'a' : 'o');
	const fem = usaJ ? pf : setup.es.APODO_F.has(n);
	const o = fem ? 'a' : 'o';
	const A = { insufferable: 'insoportable', little: 'pequeñ' + o, bad: fem ? 'mala' : 'mal', good: fem ? 'buena' : 'buen', wretched: 'miserable',
		baleful: 'funest' + o, cruel: 'cruel', dear: 'querid' + o };
	const D = { naughty: 'travies' + o, fallen: 'caíd' + o, fluttering: 'revoloteante' };
	const antes = [], despues = []; let mi = false;
	for (const p of pre) { if (p === 'my') mi = true; else if (A[p]) antes.push(A[p]); else if (D[p]) despues.push(D[p]); }
	let out = (mi ? 'mi ' : '') + antes.join(' ') + (antes.length ? ' ' : '') + n + (despues.length ? ' ' + despues.join(' ') : '');
	if (/^[A-Z]/.test(s)) out = out[0].toUpperCase() + out.slice(1);
	return out;
};

/* 18/11: lado de la mano guardado en inglés ("left"/"right") que el texto imprimía: "en su left mano" -> "en su mano izquierda" */
setup.es.lado = function (h) {
	return ({ left: 'izquierda', right: 'derecha', Left: 'izquierda', Right: 'derecha' })[String(h)] || '';
};

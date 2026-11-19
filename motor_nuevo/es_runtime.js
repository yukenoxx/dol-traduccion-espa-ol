/* Motor nuevo (español): traductor mínimo de respaldo para textos que el juego arma en JavaScript o variables
   (nombres de muebles, prendas, objetos...). Solo coincidencias EXACTAS en un diccionario pequeño, una vez por nodo:
   no parte frases ni traduce trozos, así que no puede romper la gramática ni entrar en bucles. */
(function () {
	const D = new Map(Object.entries(__RESPALDO__));
	const hechos = new WeakMap();
	const tiempo = /^(.*?\S)(\s*\(\d+:\d+\))$/;
	// acciones de combate armadas por concatenación ("Pull your " + prenda + " to the side"): plantillas con huecos,
	// solo para textos dentro de <label> (las opciones con botón de radio)
	const esc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
	const ACC = (__ACCIONES__).map(a => ({
		re: new RegExp('^' + a.en.split(/\{\d+\}/).map(esc).join('(.+?)') + '$'),
		orden: [...a.en.matchAll(/\{(\d+)\}/g)].map(m => +m[1]), es: a.es, tipos: a.tipos
	}));
	const OBJ = { him: 'lo', her: 'la', them: 'los', it: 'lo', hir: 'le' };
	function hueco(v, t) {
		if (t === 'pos') return '';
		if (t === 'obj') return OBJ[v] || 'lo';
		const e = D.get(v); if (e) return e;
		const c = D.get(v[0].toUpperCase() + v.slice(1)); if (c) return c[0].toLowerCase() + c.slice(1);
		// partes del cuerpo o prendas que el juego pone en la acción ("Pull the eels from your virgin slit")
		const S = window.SugarCube && SugarCube.setup && SugarCube.setup.es;
		if (S) {
			const p = S.parte && S.parte(v); if (p) return p.txt;
			if (S.cuerpo && / and /.test(v)) { const q = S.cuerpo(v); if (q !== v) return q; }
		}
		return v;
	}
	function plantilla(k) {
		for (const a of ACC) {
			const m = k.match(a.re); if (!m) continue;
			const val = {}; a.orden.forEach((i, j) => { val[i] = m[j + 1]; });
			return a.es.replace(/\{(\d+)\}/g, (_, i) => hueco(val[i], a.tipos[i])).replace(/\s{2,}/g, ' ').trim();
		}
	}
	// textos con patrón fijo (joyería: "0.5ct Ruby ring" -> "Anillo de rubí de 0,5 quilates")
	const GEMA = { diamond: 'diamante', 'black diamond': 'diamante negro', amethyst: 'amatista', aquamarine: 'aguamarina', emerald: 'esmeralda',
		morganite: 'morganita', opal: 'ópalo', ruby: 'rubí', sapphire: 'zafiro', spinel: 'espinela', tanzanite: 'tanzanita', topaz: 'topacio', 'faux jewel': 'joya falsa' };
	const PATRONES = [
		[/^(\d+(?:\.\d+)?)\s*ct ([a-z ]+?) ring$/i, (m, cap) => (cap ? 'Anillo' : 'anillo') + ' de ' + (GEMA[m[2].toLowerCase()] || m[2]) + ' de ' + m[1].replace('.', ',') + ' quilates'],
		[/^(\d+(?:\.\d+)?)\s*ct ([a-z ]+?) stud earrings$/i, (m, cap) => (cap ? 'Aretes' : 'aretes') + ' de botón de ' + (GEMA[m[2].toLowerCase()] || m[2]) + ' de ' + m[1].replace('.', ',') + ' quilates'],
		// avisos de estadísticas de statDisplay.statChange: "+ + Thigh skill" -> "+ + Habilidad de muslos"
		[/^((?:[+-] ?)+)(\D.*)$/, m => { const t = D.get(m[2]) || posesivo(m[2]); return t ? m[1] + t : undefined; }],
		// "Robin's Amor" (statChange con nombre del PNJ) -> "Amor de Robin"
		[/^[A-Z][\w ]*'s .+$/, m => posesivo(m[0])],
		// números escritos en inglés ("twenty-seven" -> "veintisiete")
		[/^(?:[a-z]+(?:-[a-z]+)?)$/i, (m, cap) => { const r = numero(m[0]); return r && (/^[A-Z]/.test(m[0]) ? r[0].toUpperCase() + r.slice(1) : r); }],
		[/^Sleep for (\d+) hours?$/, m => 'Dormir ' + m[1] + (m[1] === '1' ? ' hora' : ' horas')],
		// conjuntos de ropa: "Wear Everyday" / "Wear School and climb in bed" (el nombre puede ser uno que puso el jugador)
		[/^Wear (.+?)( and climb in bed)?$/, m => 'Ponerte el conjunto «' + (D.get(m[1]) || m[1]) + '»' + (m[2] ? ' y meterte a la cama' : '')],
		[/^custom (\d+) clothes$/i, m => 'ropa personalizada ' + m[1]],
		// vestidor: "You were unable to find any X o Y in your Orphanage wardrobe." (los nombres ya vienen traducidos por formatList)
		[/^You were unable to find any (.+) in your (.+?)( to replace what you're already wearing)?\.$/,
			m => 'No encontraste ' + m[1] + ' en tu ' + (D.get(m[2]) || m[2]) + (m[3] ? ' para reemplazar lo que ya llevas puesto' : '') + '.'],
		[/^Posture \(x(\d+(?:\.\d+)?) effectiveness due to English skill\)$/, m => 'Postura (efectividad x' + m[1] + ' por tu habilidad en inglés)'],
		[/^Bottom size \((.+)\)$/, m => 'Tamaño del trasero (' + (D.get(m[1]) || m[1]) + ')'],
		[/^classic solitaire ([a-z ]+?) pendant$/i, (m, cap) => (cap ? 'Colgante' : 'colgante') + ' solitario clásico de ' + (GEMA[m[1].toLowerCase()] || m[1])],
	];
	const UNI = { one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, ten: 10, eleven: 11, twelve: 12, thirteen: 13,
		fourteen: 14, fifteen: 15, sixteen: 16, seventeen: 17, eighteen: 18, nineteen: 19 };
	const DEC = { twenty: 20, thirty: 30, forty: 40, fifty: 50, sixty: 60, seventy: 70, eighty: 80, ninety: 90 };
	const ES = ['', 'uno', 'dos', 'tres', 'cuatro', 'cinco', 'seis', 'siete', 'ocho', 'nueve', 'diez', 'once', 'doce', 'trece', 'catorce', 'quince',
		'dieciséis', 'diecisiete', 'dieciocho', 'diecinueve', 'veinte', 'veintiuno', 'veintidós', 'veintitrés', 'veinticuatro', 'veinticinco',
		'veintiséis', 'veintisiete', 'veintiocho', 'veintinueve'];
	const DECES = { 30: 'treinta', 40: 'cuarenta', 50: 'cincuenta', 60: 'sesenta', 70: 'setenta', 80: 'ochenta', 90: 'noventa' };
	function numero(w) {
		const p = w.toLowerCase().split('-'); let n;
		if (p.length === 1) n = UNI[p[0]] ?? DEC[p[0]];
		else if (DEC[p[0]] && UNI[p[1]] && UNI[p[1]] < 10) n = DEC[p[0]] + UNI[p[1]];
		if (!n || n >= 100) return null;
		if (n < 30) return ES[n];
		const d = Math.floor(n / 10) * 10, u = n % 10;
		return DECES[d] + (u ? ' y ' + ES[u] : '');
	}
	function posesivo(s) {
		const m = s.match(/^([A-Z][\w ]*)'s (.+)$/); if (!m) return undefined;
		const st = D.get(m[2]) || (/[áéíóúñ]|^(Amor|Respeto|Afecto|Lujuria)$/.test(m[2]) ? m[2] : null);
		return st ? st + ' de ' + m[1] : undefined;
	}
	function patron(k) {
		for (const [re, f] of PATRONES) {
			const m = k.match(re); if (!m) continue;
			const r = f(m, /^[A-Z0-9]/.test(k)); if (r) return r;   // sin resultado: se prueba el siguiente patrón
		}
		return undefined;
	}
	function nodo(n) {
		const v = n.nodeValue; if (!v || hechos.get(n) === v) return;
		const m = v.match(/^(\s*)([\s\S]*?)(\s*)$/); const k = m[2];
		if (!k || !/[A-Za-z]{2}/.test(k)) { hechos.set(n, v); return; }
		let es = D.get(k);
		if (es === undefined) { const t = k.match(tiempo); if (t && D.has(t[1])) es = D.get(t[1]) + t[2]; }
		if (es === undefined && /^[a-z]/.test(k)) { const c = D.get(k[0].toUpperCase() + k.slice(1)); if (c) es = c[0].toLowerCase() + c.slice(1); }
		if (es === undefined && ACC.length && n.parentElement && n.parentElement.closest('label')) es = plantilla(k);
		if (es === undefined && /\d\s*ct |solitaire|^Posture \(|^Bottom size \(|^[+-] |^Sleep for \d|^Wear |^custom \d|^You were unable to find/i.test(k) ||
			/^(?:(?:twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)(?:-[a-z]+)?|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen)$/i.test(k)) es = patron(k);
		// partes del cuerpo que el juego imprime sueltas ("full breasts", "hefty cock") -> setup.es.parte
		if (es === undefined && /^[a-z][a-z -]*\b(breasts?|chest|cock|dick|penis|pussy|nipples?|clit|vagina|anus|ass|butt|bottom|slit|labia|balls|thighs?)$/.test(k)) {
			const S2 = window.SugarCube && SugarCube.setup && SugarCube.setup.es, p = S2 && S2.parte && S2.parte(k);
			if (p) es = p.txt;
			else if (S2 && S2.cuerpo && / and /.test(k)) { const c = S2.cuerpo(k); if (c && c !== k) es = c; }   // "virgin vagina and nipples"
		}
		// prendas con adjetivo o con "Your": "exposed plain panties" -> "calzones lisos expuestos", "Your plain panties" -> "Tus calzones lisos"
		if (es === undefined && /^[A-Za-z]/.test(k) && k.length < 60) {
			const S3 = window.SugarCube && SugarCube.setup && SugarCube.setup.es;
			if (S3 && S3.prendas) {
				const my = k.match(/^([Yy]our) (.+)$/);
				if (my && S3.prendas[my[2].toLowerCase()]) es = S3.tuPrenda(my[2], my[1] === 'Your');
				else {
					const ma = k.match(/^([a-z]+) (.+)$/);
					if (ma && S3.prendas[ma[2].toLowerCase()] && S3.cuerpoA[ma[1]]) es = S3.datoPrenda(ma[2]).txt + ' ' + S3.adjPrenda(ma[2], S3.cuerpoA[ma[1]]);
				}
			}
		}
		// condones: "a plain condom" / "a light blue condom" -> "un condón liso" / "un condón azul claro"
		if (es === undefined) {
			const mc = k.match(/^(an?) (.+?) condom$/i);
			if (mc) { const c = D.get(mc[2]) || D.get(mc[2][0].toUpperCase() + mc[2].slice(1)); es = (mc[1][0] === 'A' ? 'Un' : 'un') + ' condón ' + (c ? c.toLowerCase() : mc[2]); }
		}
		if (es !== undefined && es !== k) {
			let nv = m[1] + es + m[3];
			// concordancia (es_setup.js): "tu calzones" -> "tus calzones", también si el "tu " quedó en el nodo anterior
			const S = window.SugarCube && SugarCube.setup && SugarCube.setup.es;
			if (S && S._plRe) {
				nv = nv.replace(S._plRe, (_, a, p, s) => a + p + 's ' + s).replace(S._ladoRe, (_, a, l, g, s) => a + s + ' ' + l + g);
				const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); w.currentNode = n;
				const p = w.previousNode();
				if (p && /(^|[^\wáéíóúñ])[TtSs]u $/.test(p.nodeValue) && S._plIni.test(nv.trimStart())) p.nodeValue = p.nodeValue.slice(0, -1) + 's ';
			}
			hechos.set(n, nv); n.nodeValue = nv;
			// el artículo del nodo anterior puede no concordar con lo que se acaba de traducir ("un " + "mujer musculosa")
			if (S && S.articulos) {
				const w2 = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); w2.currentNode = n;
				const ant = w2.previousNode();
				if (ant) S.articulos([ant, n]);
			}
		}
		else hechos.set(n, v);
	}
	function arbol(r) {
		if (r.nodeType === 3) return nodo(r);
		if (r.nodeType !== 1 || r.closest('script,style,textarea')) return;
		const w = document.createTreeWalker(r, NodeFilter.SHOW_TEXT); let n;
		while ((n = w.nextNode())) nodo(n);
	}
	function inicio() {
		arbol(document.body);
		// la concordancia ("tu calzones" -> "tus", "su derecha mano" -> "su mano derecha") de lo que el juego agrega después
		// de mostrar el pasaje (<<replace>>, <<append>>) se hace UNA vez por tanda, sobre las raíces sin repetir
		// (antes era una vez por cada elemento agregado: ~100 ms extra por escena)
		const pendientes = new Set(); let programado = false;
		const concordarPendientes = () => {
			programado = false;
			const S = window.SugarCube && SugarCube.setup && SugarCube.setup.es;
			const raices = [...pendientes].filter(e => e.isConnected); pendientes.clear();
			if (!S || !S.concordarTexto) return;
			for (const e of raices) if (!raices.some(o => o !== e && o.contains(e))) S.concordarTexto(e);
		};
		new MutationObserver(rs => {
			for (const r of rs) {
				if (r.type === 'characterData') nodo(r.target);
				else for (const n of r.addedNodes) {
					arbol(n);
					const el = n.nodeType === 1 ? n : n.parentElement;   // también texto suelto agregado por <<replace>>
					if (el && !el.closest('script,style,textarea')) pendientes.add(el);
				}
			}
			if (pendientes.size && !programado) { programado = true; queueMicrotask(concordarPendientes); }
		}).observe(document.body, { childList: true, subtree: true, characterData: true });
	}
	if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', inicio, { once: true }); else inicio();
})();

// Revisión estática: intenta compilar cada expresión de <<set>>/<<if>>/<<elseif>>/<<run>>/<<print>>/<<=>>/<<link ...>> de todos
// los pasajes (con Scripting.parse de SugarCube). Devuelve {total, fallas: [[pasaje, macro]]}. No ejecuta nada.
window.revisarSintaxis = function () {
	const { Scripting } = SugarCube;
	const fallas = []; let total = 0;
	const RE = /<<(set|if|elseif|run|print|=|-|unset|switch|case|for)\s+([\s\S]*?)>>(?!>)/g;
	for (const el of document.querySelectorAll('tw-passagedata')) {
		const t = el.textContent, nombre = el.getAttribute('name');
		// macros con << >> anidadas no se separan bien con regex: se saltan las que contienen "<<"
		let m; RE.lastIndex = 0;
		while ((m = RE.exec(t))) {
			const tipo = m[1]; let ex = m[2];
			if (ex.includes('<<')) continue;
			if (tipo === 'for') { if (/\brange\b/.test(ex)) ex = ex.replace(/^.*\brange\b/, ''); else ex = ex.replace(/;/g, ','); }
			if (tipo === 'case') ex = '[' + ex + ']';
			total++;
			try { new Function('return (' + Scripting.parse(ex) + ')'); }
			catch (e) {
				try { new Function(Scripting.parse(ex)); } catch (e2) { fallas.push([nombre, m[0].slice(0, 300), e2.message]); }
			}
		}
	}
	return { total, fallas };
};

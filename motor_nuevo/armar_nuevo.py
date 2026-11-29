"""Motor nuevo — arma un HTML de prueba: juego original con el código de los pasajes en español
(salida/pasajes_es.json + correcciones de Qwen), widgets en español y es_setup.js. SIN el motor de Codex.
Salida: extraido/JUEGO/DoLPlus/_motor_nuevo.html (archivo de prueba)."""
import re, html, json, sys, hashlib
from pathlib import Path
import widgets_es as W
RAIZ = Path(__file__).resolve().parent.parent
M = RAIZ / 'motor_nuevo'
ORIG = RAIZ / 'extraido' / 'Proyecto' / 'work' / 'original.html'
SAL = RAIZ / 'extraido' / 'JUEGO' / 'DoLPlus' / '_motor_nuevo.html'
# otro juego (vanilla, New World...): python armar_nuevo.py <original.html> <salida.html>
PLUS = ORIG
if len(sys.argv) == 3: ORIG, SAL = Path(sys.argv[1]), Path(sys.argv[2])

# Partes del cuerpo del jugador: el final de cada widget imprime en español con setup.es.cuerpo (es_setup.js).
# La sensibilidad ("sensitive ") se imprimía aparte ANTES del sustantivo; ahora se junta para ponerla después.
_SENS = lambda w, var='_text_output2': f'<<if {w}>><<silently>><<{"bottomsensitivity" if "bottom" in w else "breastsensitivity"}>><</silently>><<set _es_s to {var}>><<else>><<set _es_s to "">><</if>>'
CUERPO = {
    'bottom': ('<<if !_bottomSensitivityDescribed>><<bottomsensitivity>><</if>><<print _text_output>>',
               _SENS('!_bottomSensitivityDescribed') + '<<print setup.es.cuerpo(_es_s + _text_output)>>'),
    'bottomsimple': ('<<print _text_output>>', '<<print setup.es.cuerpo(_text_output)>>'),
    'penis': ('<<print _text_output>>', '<<print setup.es.cuerpo(_text_output)>>'),
    'pussy': ('<<print _text_output>>', '<<print setup.es.cuerpo(_text_output)>>'),
    'genitals': ('<<print _text_output>>', '<<print setup.es.cuerpo(_text_output)>>'),
    'breastssimple': ('<<print _text_output>>', '<<print setup.es.cuerpo(_text_output)>>'),
    'breasts': ('<<if !_breastSensitivityDescribed or _args[0]>><<breastsensitivity>><</if>><<print _text_output>>',
                _SENS('!_breastSensitivityDescribed or _args[0]') + '<<print setup.es.cuerpo(_es_s + _text_output)>>'),
    'nipple': ('<<if !_breastSensitivityDescribed>><<breastsensitivity>><</if>><<print "pezón">>',
               _SENS('!_breastSensitivityDescribed') + '<<print setup.es.cuerpo(_es_s + "nipple")>>'),
    'nipples': ('<<nipple>>s', _SENS('!_breastSensitivityDescribed') + '<<print setup.es.cuerpo(_es_s + "nipples")>>'),
    'lewdness': ('<span class="lewd">_text_output</span>', '<span class="lewd"><<print setup.es.lewd(_text_output)>></span>'),
}

def _igual_plus(nombre, en_cod):
    """¿El pasaje es idéntico al de DoLPlus? (texto completo o, en el repositorio, su huella md5)"""
    v = PLUS_P.get(nombre)
    if isinstance(v, tuple): return v[1] == hashlib.md5(en_cod.encode('utf-8')).hexdigest()
    return v == en_cod

def main():
    s = ORIG.read_text(encoding='utf-8')
    global PLUS_P, PLUS_LIN
    DATOS = RAIZ / 'datos'
    if ORIG != PLUS and not PLUS.exists() and (DATOS / 'plus.json').exists():
        # repositorio: sin el juego DoLPlus; huellas de sus pasajes + borradores por línea ya exportados
        _pl = json.load(open(DATOS / 'plus.json', encoding='utf-8'))
        PLUS_P = {k: ('#md5', h) for k, h in _pl['huellas'].items()}; PLUS_LIN = _pl['lineas']
    else:
        PLUS_P = {} if ORIG == PLUS else {html.unescape(m.group(1)): html.unescape(m.group(2)) for m in re.finditer(
            r'<tw-passagedata[^>]*name="([^"]*)"[^>]*>(.*?)</tw-passagedata>', PLUS.read_text(encoding='utf-8'), re.S)}
        PLUS_LIN = None
    # línea inglesa de DoLPlus -> su borrador en pasajes_es.json (si el pasaje del Plus tenía las mismas líneas):
    # en otro juego, una línea igual dentro de un pasaje que cambió usa ese borrador y no uno armado palabra por palabra
    if PLUS_LIN is None:
        PLUS_LIN = {}
        _pas0 = json.load(open(M / 'salida' / 'pasajes_es.json', encoding='utf-8')) if PLUS_P else {}
    else:
        _pas0 = {}
    for k, v in (PLUS_P.items() if _pas0 else []):
        e = _pas0.get(k)
        if not e: continue
        a, b = v.split('\n'), e.split('\n')
        if len(a) != len(b): continue
        for x, y in zip(a, b):
            x, y = x.strip(), y.strip()
            if x and y and x != y: PLUS_LIN.setdefault(x, y)
    pas = json.load(open(M / 'salida' / 'pasajes_es.json', encoding='utf-8'))
    # líneas corregidas (paso 3): {línea inglesa: línea española}. Las que Qwen no corrigió pasan por la prepasada.
    import reensamblar as RE, corregir_lineas as CL, collections, latino as L, solo_codigo as SC, segunda_persona as SP
    d0 = RE.diccionario()
    # etiquetas de botones/notas/diálogos cortos que el diccionario no tenía (traducidas a mano)
    ETQ = json.load(open(M / 'etiquetas_es.json', encoding='utf-8'))
    MANUAL = json.load(open(M / 'lineas_manual.json', encoding='utf-8')) if (M / 'lineas_manual.json').exists() else {}
    # otro juego o mod: líneas propias fuera de motor_nuevo para que no lleguen al repositorio del vanilla
    import os
    if os.environ.get('DOL_LINEAS_EXTRA') and Path(os.environ['DOL_LINEAS_EXTRA']).exists():
        MANUAL.update({k: v for k, v in json.load(open(os.environ['DOL_LINEAS_EXTRA'], encoding='utf-8')).items() if not k.startswith('_')})
    PLIT = {k: v for k, v in json.load(open(M / 'pasaje_literales.json', encoding='utf-8')).items() if not k.startswith('_')} if (M / 'pasaje_literales.json').exists() else {}
    import pulido_es as PU
    FINALES = {k: v for k, v in json.load(open(M / 'finales_es.json', encoding='utf-8')).items() if k != '_nota'} if (M / 'finales_es.json').exists() else {}
    EITHER = {k: v for k, v in json.load(open(M / 'either_es.json', encoding='utf-8')).items() if k != '_nota'} if (M / 'either_es.json').exists() else {}
    lin = json.load(open(M / 'salida' / 'lineas_es.json', encoding='utf-8')) if (M / 'salida' / 'lineas_es.json').exists() else {}
    # versiones anteriores de cada línea (respaldo si la última no pasa los controles)
    previas = [json.load(open(M / 'salida' / f, encoding='utf-8')) for f in ('lineas_es_rev2.json', 'lineas_es_audit1.json', 'lineas_es_qwen1.json')
               if (M / 'salida' / f).exists()]
    # versiones de Qwen descartadas en la revisión manual (revisar_qwen.py): {inglés: versión mala}
    vetadas = json.load(open(M / 'salida' / 'vetadas.json', encoding='utf-8')) if (M / 'salida' / 'vetadas.json').exists() else {}
    import codigo_es as CE0, gramatica as G
    CODIGO = CE0.cargar(lin, vetadas)
    cambios = {'pron': 0, 'persona': 0, 'lineas_qwen': 0, 'lineas_pre': 0, 'vars_sep': 0, 'cuerpo': 0}
    def separar_vars(en, es):
        """Una variable pegada a una palabra ("$worn.legs.nameexponiendo") cambia de nombre: se separa con un espacio."""
        VAR = r'\$[A-Za-z_]\w*(?:\.[A-Za-z_]\w*)*'
        ven = set(re.findall(VAR, en))
        def r(m):
            t = m.group(0)
            if t in ven: return t  # nombre real ($enemyhealthmax, $averydatedone...)
            for v in sorted(ven, key=len, reverse=True):
                if t.startswith(v) and t[len(v)].isalpha():
                    cambios['vars_sep'] += 1
                    return v + ' ' + t[len(v):]
            return t
        return re.sub(VAR, r, es)
    def comillas_ok(en, es):
        """Qwen a veces borra la comilla de apertura o cierre de un diálogo: no puede tener menos comillas que el
        inglés ni quedar con paridad distinta (sí puede agregar un par, p. ej. 'Great Hawk' -> "Gran Halcón")."""
        fuera = lambda t: re.sub(r'<<.*?>>', '', t)   # las comillas de los argumentos de macros no cuentan
        a, b = fuera(en).count('"'), fuera(re.sub(r'[«»]', '"', es)).count('"')
        if '&quot;' in es or '&lt;' in es: return False   # Qwen devolvió HTML escapado
        return b >= a and (b - a) % 2 == 0
    def reparar_comillas(en, es):
        """Repone la comilla inicial/final de un diálogo si el inglés la tiene y Qwen la quitó
        (después de las macros iniciales tipo <<case 2>> o antes de las finales tipo <</if>>)."""
        if '"' not in en: return es
        pre = lambda t: re.match(r'^(\s*(?:<<[^<>]*>>\s*)*)', t).group(1)
        pe, ps = pre(en), pre(es)
        if en[len(pe):].startswith('"') and not es[len(ps):].startswith(('"', '«')):
            es = es[:len(ps)] + '"' + es[len(ps):]
        if en.rstrip().endswith('"') and not es.rstrip().endswith(('"', '»')):
            es = es.rstrip() + '"' + es[len(es.rstrip()):]
        # al revés: el diálogo sigue en la línea siguiente y Qwen lo "cerró" con una comilla final que el inglés no tiene
        fuera = lambda t: re.sub(r'<<.*?>>', '', t).count('"')
        if not en.rstrip().endswith('"') and es.rstrip().endswith('"') and fuera(es) == fuera(en) + 1:
            r = es.rstrip(); es = r[:-1] + es[len(r):]
        return es
    def he_ok(en, es):
        """Qwen a veces cambia <<He>> (sujeto: él/ella) por <<El>> (artículo: el/la) -> "el te ayuda"."""
        return not (re.match(r'^\s*(?:<<[^<>]*>>\s*)*<<He>>', en) and re.match(r'^\s*(?:<<[^<>]*>>\s*)*<<El>>\s+(?:te|se|lo|la|le|me|nos|les)\b', es))
    def esqueleto_ok(en, es):
        """La línea traducida conserva la sintaxis de los bordes: `clave: \\`` al inicio, `\\`,` / `)>>` al final,
        mismas comillas invertidas y nada de basura JSON de Qwen."""
        if es.count('`') != en.count('`') or re.search(r'\*\*/?json|\}\]\}|\{"i"', es): return False
        fin = re.search(r'[`)\]};,]+\s*$', en); fin_es = re.search(r'[`)\]};,]+\s*$', es)
        if (fin.group(0).strip() if fin else '') != (fin_es.group(0).strip() if fin_es else ''): return False
        ini = re.match(r'^\s*\w+\s*:\s*`', en)
        if ini and not es.lstrip().startswith(ini.group(0).strip()): return False
        return True
    def sub(m):
        nombre = html.unescape(m.group(2)); tags = m.group(3)
        cod = pas.get(nombre)
        en_cod = html.unescape(m.group(4))
        # pasajes_es.json se hizo con DoLPlus: si en este juego el pasaje cambió (o es nuevo), se arma línea por línea
        if ORIG != PLUS and not _igual_plus(nombre, en_cod):
            cod = en_cod + '\n\x00'   # cuenta de líneas distinta -> rearmado por línea (abajo)
            cambios['pasaje_distinto'] = cambios.get('pasaje_distinto', 0) + 1
        if cod is None: return m.group(0)
        # si el diccionario perdió o juntó líneas (Chef Opening Gwylan: 98 en vez de 99), el pasaje se rearma línea por línea
        # desde el original con el mismo borrador por línea, para que todo lo de abajo (código, Qwen) quede alineado
        if cod.count('\n') != en_cod.count('\n'):
            def borr(x):
                ind = x[:len(x) - len(x.lstrip())]; s0 = x.strip()
                if not s0: return x
                e0 = {'pal': 0, 'ok': 0, 'falta': 0, 'faltan': collections.Counter(), 'mac_ok': 0, 'mac_falta': 0}
                t0 = PLUS_LIN.get(s0) or RE.pasaje_es(s0, d0, e0)
                return x if t0 == s0 else ind + t0 + x[len(x.rstrip()):]   # conserva espacios del final
            cod = '\n'.join(borr(x) for x in en_cod.split('\n')); cambios['pasaje_realineado'] = cambios.get('pasaje_realineado', 0) + 1
        # el diccionario (pasajes_es) tradujo palabras de algunas líneas de JavaScript ("let" -> "deja", claves "lower:" ->
        # "inferior:", valores "soft"): esas líneas vuelven a ser las originales (los pasajes tienen las mismas líneas)
        le, lc = en_cod.split('\n'), cod.split('\n')
        if len(le) == len(lc):
            for i, (a, b) in enumerate(zip(le, lc)):
                if a != b and SC.es_js(a):
                    lc[i] = a; cambios['js_restaurado'] = cambios.get('js_restaurado', 0) + 1
            cod = '\n'.join(lc)
        # el contenido de <<script>>...<</script>> es JavaScript: siempre el original
        bs_en = re.findall(r'<<(?:twine)?script>>.*?<</(?:twine)?script>>', en_cod, re.S)
        bs_es = list(re.finditer(r'<<(?:twine)?script>>.*?<</(?:twine)?script>>', cod, re.S))
        if bs_en and len(bs_en) == len(bs_es):
            for mm, orig in reversed(list(zip(bs_es, bs_en))):
                if mm.group(0) != orig:
                    cod = cod[:mm.start()] + orig + cod[mm.end():]; cambios['script_restaurado'] = cambios.get('script_restaurado', 0) + 1
        for linea in en_cod.split('\n'):
            l = linea.strip()
            if not l or ('<<' not in l and l not in lin and l not in MANUAL): continue
            est = {'pal': 0, 'ok': 0, 'falta': 0, 'faltan': collections.Counter(), 'mac_ok': 0, 'mac_falta': 0}
            if l in MANUAL:   # líneas traducidas a mano (lineas_manual.json): mandan sobre Qwen y el diccionario
                if cod.count('\n') == en_cod.count('\n'):   # por posición: todas las veces que aparece la línea
                    lc3 = cod.split('\n'); hubo = False
                    for i3, a3 in enumerate(en_cod.split('\n')):
                        if a3.strip() == l: lc3[i3] = a3[:len(a3) - len(a3.lstrip())] + MANUAL[l]; hubo = True
                    if hubo: cod = '\n'.join(lc3); cambios['manual'] = cambios.get('manual', 0) + 1
                else:
                    borrador = RE.pasaje_es(l, d0, est)
                    if borrador in cod: cod = cod.replace(borrador, MANUAL[l], 1); cambios['manual'] = cambios.get('manual', 0) + 1
                continue
            if l in lin:
                borrador = RE.pasaje_es(l, d0, est)
                # una comilla invertida de más/menos rompe las cadenas `...` del código (pasó en el museo)
                # <<lo>> mal usado (como "su" o sujeto) también descarta la versión; se prueba la anterior
                vers = [v for v in [lin[l]] + [p[l] for p in previas if l in p] if vetadas.get(l) != v]
                # Qwen "arregla" diálogos que abren o cierran en otra línea quitando la comilla: se repone si el inglés la tiene
                vers = [reparar_comillas(l, v) for v in vers]
                cand = [v for v in vers if esqueleto_ok(l, v) and CL.lo_ok(l, v) and SC.codigo_igual(l, v) and SC.literales_ok(l, v) and SC.nombres_ok(l, v) and he_ok(l, v) and SC.marcas_ok(l, v) and SC.logica_igual(l, v) and not SC.solo_codigo(l) and not SC.es_js(l)
                        and comillas_ok(l, v)]
                if cand and borrador not in cod and cod.count('\n') == en_cod.count('\n'):
                    # el diccionario armó esa línea distinto (dentro de un either(...) de varias líneas): se reemplaza por
                    # posición, en las líneas que en el original son exactamente esta
                    es_l = CL.latam(cand[0] if '«' in l else re.sub(r'[«»]', '"', cand[0]))
                    lc2 = cod.split('\n'); hubo = False
                    for i2, a2 in enumerate(en_cod.split('\n')):
                        if a2.strip() == l:
                            lc2[i2] = a2[:len(a2) - len(a2.lstrip())] + separar_vars(l, es_l); hubo = True
                    if hubo: cod = '\n'.join(lc2); cambios['lineas_qwen'] += 1; cambios['por_posicion'] = cambios.get('por_posicion', 0) + 1
                elif borrador in cod and cand:
                    if cand[0] != lin[l]: cambios['version_previa'] = cambios.get('version_previa', 0) + 1
                    # el juego usa comillas rectas en los diálogos; Qwen a veces pone «»; vocabulario latino (coger, no follar)
                    es_l = CL.latam(cand[0] if '«' in l else re.sub(r'[«»]', '"', cand[0]))
                    cod = cod.replace(borrador, separar_vars(l, es_l), 1); cambios['lineas_qwen'] += 1
                elif borrador in cod: cambios['rechazo_lo_o_bordes'] = cambios.get('rechazo_lo_o_bordes', 0) + 1
            elif CL.POSES.search(l):
                borrador = RE.pasaje_es(l, d0, est); pre = CL.prepasada(l, borrador)
                if pre != borrador and borrador in cod: cod = cod.replace(borrador, separar_vars(l, pre), 1); cambios['lineas_pre'] += 1
        # "Los $NPCList[_n].fullDescription se te cae encima": la descripción del enemigo se imprimía en inglés con un
        # artículo adivinado por el diccionario; se cambia por la versión española con su artículo (solo fuera de macros)
        def npc_art(mm):
            art, var, campo = mm.group(1), mm.group(2), mm.group(3)
            cap = art[0].isupper()
            f = f'setup.es.elNpc({var}, {"true" if cap else "false"})' if campo == 'fullDescription' else f'setup.es.art(setup.es.tipoEs({var}.type), {"true" if cap else "false"})'
            cambios['npc_desc'] = cambios.get('npc_desc', 0) + 1
            return f'<<print {f}>>'
        partes = re.split(r'(<<.*?>>)', cod)
        for i in range(0, len(partes), 2):
            # vosotros -> ustedes y follar -> coger en todo el texto visible (no dentro de <<script>>)
            if not (i and partes[i - 1].startswith('<<script')):
                antes = partes[i]; partes[i] = G.corregir(L.venirse(L.orden_lado(L.ustedes(CL.latam(partes[i])))))
                if partes[i] != antes: cambios['latino'] = cambios.get('latino', 0) + 1
            partes[i] = re.sub(r"(?<![A-Za-z])(Los|Las|El|La|The|los|las|el|la|the)\s+(\$NPCList\[[^\]]+\])\.(fullDescription|type)(?![A-Za-z'])", npc_art, partes[i])
        cod = ''.join(partes)
        # textos visibles pasados como argumento de macros (botones, pestañas, notas, opciones con valor aparte):
        # se traducen con el diccionario solo si hay traducción exacta; <<option>> solo si trae un segundo argumento (el valor)
        def etiqueta(mm):
            mac, txt, resto = mm.group(1), mm.group(2), mm.group(3)
            if re.search(r'[$_]\w', txt) or (mac == 'option' and not re.match(r'\s+\S', resto)): return mm.group(0)
            # el texto puede ir con HTML alrededor (ícono antes, " *" rojo después): se traduce solo el texto
            clave = re.sub(r'<[^>]*>', '', txt).strip().rstrip('*').strip()
            if clave not in txt: return mm.group(0)
            es = ETQ.get(clave) or d0.get(clave) or (d0.get(clave + ' *') or '').rstrip('*').strip() or None
            if not es or es == clave or '"' in es or not re.search(r'[A-Za-z]{2}', clave): return mm.group(0)
            cambios['etiquetas'] = cambios.get('etiquetas', 0) + 1
            return f'<<{mac} "' + txt.replace(clave, es, 1) + '"' + resto
        cod = re.sub(r'<<(settingsTabButton|numberStepper|button|link|add_link|note|gagged_speech|option)\s+"((?:[^"<>]|<(?!<)|>(?!>))*)"(\s*[^>]?)', etiqueta, cod)
        # condiciones partidas en varias líneas (<<if $a and\n !x("any") and\n $b>>): esas líneas son código, van como el
        # original (Qwen tradujo "and" -> "y"). En la línea que cierra, solo la parte antes de ">>".
        le, lc = en_cod.split('\n'), cod.split('\n')
        if len(le) == len(lc):
            idx = SC.lineas_logica(le)
            for i in sorted(idx):
                if lc[i] == le[i]: continue
                # elemento de una lista de diálogos dentro de <<run x.pushUnique(\n"...",\n)>>: solo cambió el texto entre comillas
                if re.match(r'''^\s*(["`])(?:\\.|(?!\1).)*\1\s*,?\s*(?:\)\s*>>)?\s*$''', le[i]) and SC.esqueleto_js(le[i]) == SC.esqueleto_js(lc[i]): continue
                cierra = (i + 1) not in idx and '>>' in le[i]
                if cierra and '>>' in lc[i]:
                    pe, ps = le[i][:le[i].index('>>')], lc[i][:lc[i].index('>>')]
                    if pe != ps: lc[i] = pe + lc[i][len(ps):]; cambios['logica_restaurada'] = cambios.get('logica_restaurada', 0) + 1
                else:
                    lc[i] = le[i]; cambios['logica_restaurada'] = cambios.get('logica_restaurada', 0) + 1
            cod = '\n'.join(lc)
        # textos de enlace [[texto|destino]] traducidos por Qwen (hacer_enlaces.py): por línea alineada, en el mismo orden;
        # solo cambia el texto, nunca el destino
        le, lc = en_cod.split('\n'), cod.split('\n')
        if len(le) == len(lc):
            RX = re.compile(r'\[\[([^\]|]+)\|([^\]]+)\]\]')
            for i2, (a2, b2) in enumerate(zip(le, lc)):
                if '[[' not in a2: continue
                le_l, lc_l = list(RX.finditer(a2)), list(RX.finditer(b2))
                if len(le_l) != len(lc_l): continue
                for me, mc in reversed(list(zip(le_l, lc_l))):
                    t = me.group(1).strip(); es_t = lin.get(t)
                    if not isinstance(es_t, str) or es_t == t or vetadas.get(t) == es_t or mc.group(2) != me.group(2): continue
                    if any(c in es_t for c in '[]|\n') or not (esqueleto_ok(t, es_t) and CL.lo_ok(t, es_t) and he_ok(t, es_t) and SC.nombres_ok(t, es_t) and SC.marcas_ok(t, es_t) and SC.logica_igual(t, es_t)): continue
                    es_t = L.venirse(L.ustedes(CL.latam(es_t)))
                    b2 = b2[:mc.start(1)] + es_t + b2[mc.end(1):]; cambios['enlaces'] = cambios.get('enlaces', 0) + 1
                lc[i2] = b2
            cod = '\n'.join(lc)
        # macros de lógica de una línea (<<if $x is "a" or ...>>, <<set ...>>) que el diccionario o Qwen alteraron
        # ("is" -> "es", "or" -> "o"): se reponen las del original, en orden, si la línea tiene las mismas
        le, lc = en_cod.split('\n'), cod.split('\n')
        if len(le) == len(lc):
            for i2, (a2, b2) in enumerate(zip(le, lc)):
                if '<<' not in a2: continue
                ma, mb = list(SC._MLOG.finditer(a2)), list(SC._MLOG.finditer(b2))
                if len(ma) != len(mb) or all(x.group(0) == y.group(0) for x, y in zip(ma, mb)): continue
                for x, y in reversed(list(zip(ma, mb))):
                    if x.group(0) != y.group(0): b2 = b2[:y.start()] + x.group(0) + b2[y.end():]
                lc[i2] = b2; cambios['logica_linea'] = cambios.get('logica_linea', 0) + 1
            cod = '\n'.join(lc)
        # "You <verbo>" que el diccionario dejó en imperativo/tercera persona ("Chatea con Poppy") -> "Chateas" (segunda_persona.py)
        le, lc = en_cod.split('\n'), cod.split('\n')
        if len(le) == len(lc):
            for i2, (a2, b2) in enumerate(zip(le, lc)):
                if a2.lstrip().startswith('You '):
                    nb = SP.corregir(a2.strip(), b2)
                    if nb != b2: lc[i2] = nb; cambios['segunda_persona'] = cambios.get('segunda_persona', 0) + 1
            cod = '\n'.join(lc)
        # macros partidas en varias líneas (<<set _x to [\n"..",\n]>>, <<if $a and\n$b>>): fuera de sus cadenas "..." y `...`
        # el código debe ser idéntico al original; si no (and->y, comillas de más dentro de un diálogo), va el original entero
        # una línea traducida con un << o >> de más/menos (Qwen cortó el final: '"wags <<childhis _id>>' sin ' tail">>')
        # vuelve al original SIEMPRE: si no, la "macro" se traga cientos de líneas y la protección de abajo las pisa
        le, lc = en_cod.split('\n'), cod.split('\n')
        if len(le) == len(lc):
            for i, (a, b) in enumerate(zip(le, lc)):
                # primero "</span>" convertido en "<</span>" (ver más abajo): se repara, no cuenta como desbalance
                b2 = re.sub(r'<</(li|ul|ol|span|div|b|i|p|a|strong|em|u|small|label|mouse|td|tr|th|table|sup|sub|center|font)>',
                            lambda mm: mm.group(0) if mm.group(0) in a else '</' + mm.group(1) + '>', b)
                if b2 != b: lc[i] = b = b2; cambios['etiqueta_reparada'] = cambios.get('etiqueta_reparada', 0) + 1
                if a.count('<<') - a.count('>>') != b.count('<<') - b.count('>>'):
                    lc[i] = a; cambios['linea_desbalanceada'] = cambios.get('linea_desbalanceada', 0) + 1
            cod = '\n'.join(lc)
        ms_en, ms_es = SC.macros_multilinea(en_cod), SC.macros_multilinea(cod)
        if len(ms_en) != len(ms_es):
            # alguna línea perdió o ganó un << o >>: esas líneas vuelven al original; si igual no cuadra, pasaje en inglés
            le, lc = en_cod.split('\n'), cod.split('\n')
            if len(le) == len(lc):
                for i, (a, b) in enumerate(zip(le, lc)):
                    # solo si la línea quedó DESBALANCEADA (un << sin su >>); quitar una macro entera (<<his>> -> "su") es válido
                    if a.count('<<') - a.count('>>') != b.count('<<') - b.count('>>'):
                        lc[i] = a; cambios['linea_desbalanceada'] = cambios.get('linea_desbalanceada', 0) + 1
                cod = '\n'.join(lc)
            ms_es = SC.macros_multilinea(cod)
            if len(ms_en) != len(ms_es):
                print('  (macros multilínea desparejas: pasaje en inglés)', nombre); cod = en_cod
                ms_es = SC.macros_multilinea(cod)
        if len(ms_en) == len(ms_es):
            for (a, b), (c, d) in reversed(list(zip(ms_en, ms_es))):
                # una "macro" de miles de caracteres no es real: es un << mal cerrado del propio juego (vanilla 0.5.13:
                # "<<ejacstat><<set ...>>>" en Widgets Ejaculation) y abarcaría cientos de líneas de texto
                if b - a > 5000: continue
                # "<<his head" sin cerrar (errata del juego): la "macro" se traga <<else>>, <</if>> y párrafos enteros de texto
                if re.search(r'\n\s*<</?(?:else|elseif|if|link|switch|case|default|endevent|button)\b', en_cod[a:b]): continue
                if SC.esqueleto_js(en_cod[a:b]) != SC.esqueleto_js(cod[c:d]):
                    # primero se reponen solo las LÍNEAS de la macro cuyo código cambió (un elemento de una lista
                    # con la coma perdida no debe dejar en inglés toda la lista); si igual no cuadra, la macro entera
                    le4, lc4 = en_cod[a:b].split('\n'), cod[c:d].split('\n')
                    nuevo = None
                    if len(le4) == len(lc4):
                        lc4 = [y if SC.esqueleto_js(x) == SC.esqueleto_js(y) else x for x, y in zip(le4, lc4)]
                        nuevo = '\n'.join(lc4)
                        if SC.esqueleto_js(nuevo) != SC.esqueleto_js(en_cod[a:b]): nuevo = None
                    cod = cod[:c] + (nuevo if nuevo is not None else en_cod[a:b]) + cod[d:]
                    cambios['macro_restaurada' if nuevo is None else 'macro_reparada'] = cambios.get('macro_restaurada' if nuevo is None else 'macro_reparada', 0) + 1
        elif ms_en:
            cambios['macros_desparejas'] = cambios.get('macros_desparejas', 0) + 1
            print('  (macros multilínea desparejas)', nombre, len(ms_en), len(ms_es))
        # otra vez al final (por si una línea de Qwen o una etiqueta cayó dentro de un <<script>>)
        bs_es = list(re.finditer(r'<<(?:twine)?script>>.*?<</(?:twine)?script>>', cod, re.S))
        if bs_en and len(bs_en) == len(bs_es):
            for mm, orig in reversed(list(zip(bs_es, bs_en))):
                if mm.group(0) != orig: cod = cod[:mm.start()] + orig + cod[mm.end():]
        # textos entre comillas traducidos a mano dentro de este pasaje (pasaje_literales.json: panel de Reputación...)
        # después de restaurar los <<script>>: estos sí pueden caer dentro de uno (nombres de las barras de relación)
        for en_l, es_l in PLIT.get(nombre, {}).items():
            if en_l in cod: cod = cod.replace(en_l, es_l); cambios['pasaje_literales'] = cambios.get('pasaje_literales', 0) + 1
        # opciones de <<print either(...)>> que imprimían inglés dentro de frases ya traducidas (either_es.json)
        for en_e, es_e in EITHER.items():
            if en_e in cod: cod = cod.replace(en_e, es_e); cambios['either_es'] = cambios.get('either_es', 0) + 1
        # "</span><<macro>>" que la traducción dejó como "<</span><<macro>>": SugarCube lo imprime ("...logros<</li>")
        def _cierre(mm):
            if mm.group(0) in en_cod: return mm.group(0)
            cambios['etiqueta_reparada'] = cambios.get('etiqueta_reparada', 0) + 1
            return '</' + mm.group(1) + '>'
        cod = re.sub(r'<</(li|ul|ol|span|div|b|i|p|a|strong|em|u|small|label|mouse|td|tr|th|table|sup|sub|center|font)>', _cierre, cod)
        # líneas manuales con <<set ... to "texto">> (narración de combate): las protecciones de lógica las devuelven al inglés;
        # son traducción revisada a mano, así que se vuelven a poner al final, por posición
        if MANUAL and cod.count('\n') == en_cod.count('\n'):
            lc5, el5, k5 = cod.split('\n'), en_cod.split('\n'), 0
            for i5, a5 in enumerate(el5):
                s5 = a5.strip()
                if '<<set ' in s5 and s5 in MANUAL and lc5[i5].strip() != MANUAL[s5]:
                    lc5[i5] = a5[:len(a5) - len(a5.lstrip())] + MANUAL[s5]; k5 += 1
            if k5: cod = '\n'.join(lc5); cambios['manual_set'] = cambios.get('manual_set', 0) + k5
        # <<hes>> ("he's") seguido de adjetivo sin verbo: "ella tan absorto" -> "está tan absort<<o>>" (sujeto omitido, como en español)
        def _hes(mm):
            pre, cap, args, resto = mm.group(1), mm.group(2) == 'H' or mm.group(1) == 'pS', mm.group(3) or '', mm.group(4)
            fam = 'p' if pre in ('p', 'pS', 'ps') else pre
            if fam not in W.FAMILIAS: return mm.group(0)
            q = '<<silently>><<' + mm.group(1) + mm.group(2) + 'es' + args + '>><</silently>>' + ('Está' if cap else 'está') + ' '
            mo = re.fullmatch(r'(tan |demasiado |muy |completamente |bastante )?([a-záéíóúñ]+?)([oa])', resto)
            if mo and mo.group(2) + mo.group(3) not in ('ella', 'esa', 'esta', 'una', 'la', 'lo', 'otra', 'sola'):
                return q + (mo.group(1) or '') + mo.group(2) + '<<' + fam + 'o' + args + '>>'
            return q + resto
        _ADJ = r'(?:tan |demasiado |muy |completamente |bastante )?(?:absort|distraíd|despiert|ocupad|cansad|enojad|nervios|emocionad|preocupad|avergonzad|sorprendid|desnud|dormid|perdid|tímid|segur|confundid|concentrad|asustad|excitad|mojad|atad|list|dispuest|celos|molest|borrach)[oa]'
        cod, k = re.subn(r'<<([a-zA-Z_]*?)([hH])es((?: [^>]*)?)>> (' + _ADJ + r'|(?:tan|demasiado|muy|bastante) [a-záéíóúñ]+)(?![\wáéíóúñ<])', _hes, cod)
        if k: cambios['hes_adjetivo'] = cambios.get('hes_adjetivo', 0) + k
        # cadenas visibles dentro de macros de este pasaje (<<set _x to "...">>, <<print either("...")>>, <<script>>...)
        cod, k = CE0.aplicar(cod, CODIGO.get(nombre, {}), lambda s: L.venirse(L.ustedes(CL.latam(s))))
        if k: cambios['codigo_pasajes'] = cambios.get('codigo_pasajes', 0) + k
        # objeto indirecto con macro calcado del inglés: "dar <<him>> X" -> "darle X" (gramatica.py)
        cod2 = G.corregir_macros(cod)
        if cod2 != cod: cambios['indirecto_le'] = cambios.get('indirecto_le', 0) + 1; cod = cod2
        # "la boca de <<their _args[0]>>" -> "<<their _args[0]>> boca" (su boca); "los labios de <<their X>>" -> "<<their X>>s labios" (sus)
        def _pos(mm):
            art, sus, mac = mm.group(1), mm.group(2), mm.group(3)
            pl = art in ('los', 'las')
            if pl: return '<<silently>>' + mac + '<</silently>>sus ' + sus   # el widget puede imprimir espacios: "sus" literal
            return (mac + ' ' + sus) if art != 'del' else ('de ' + mac + ' ' + sus)
        cod, k = re.subn(r'\b(el|la|los|las|del) ([a-záéíóúñ]+(?: (?:izquierd|derech)[ao]s?)?) de (<<(?:their|hisselect|his|bhis)\b[^>]*>>)(?![\wáéíóúñ])', _pos, cod)
        if k: cambios['posesivo_their'] = cambios.get('posesivo_their', 0) + k
        # seguridad: si el pasaje traducido no conserva las comillas invertidas, queda en inglés (se informa)
        if cod.count('`') != en_cod.count('`'):
            # primero se reponen solo las líneas cuya cantidad de ` cambió; si así cuadra, el resto del pasaje queda traducido
            le, lc = en_cod.split('\n'), cod.split('\n')
            if len(le) != len(lc): print('    (comillas `) cantidad de líneas distinta:', nombre, len(le), len(lc))
            if len(le) == len(lc):
                for i, (a, b) in enumerate(zip(le, lc)):
                    if a.count('`') != b.count('`'):
                        print('    (comillas `) línea repuesta:', nombre, '|', b.strip()[:120]); lc[i] = a
                cod = '\n'.join(lc)
        if cod.count('`') != en_cod.count('`'):
            print('  (comillas `) pasaje en inglés:', nombre); cambios['ingles_por_comillas'] = cambios.get('ingles_por_comillas', 0) + 1
            cod = en_cod
        if 'widget' in tags.split():
            for w, (viejo, nuevo_fin) in CUERPO.items():
                bl = [(i0, f0) for x, i0, f0 in W.bloques_widget(cod) if x == w]
                for i0, f0 in bl:
                    tramo = cod[i0:f0]
                    k = tramo.rfind(viejo)
                    if k < 0 and '<<print _text_output>>' in tramo:   # versión distinta del widget (vanilla 0.5.13): frase completa
                        viejo, nuevo_fin = '<<print _text_output>>', '<<print setup.es.cuerpo(_text_output)>>'; k = tramo.rfind(viejo)
                    if k < 0: print('  (cuerpo) no encontré el final de', w); continue
                    cod = cod[:i0] + tramo[:k] + nuevo_fin + tramo[k + len(viejo):] + cod[f0:]; cambios['cuerpo'] += 1
            en_cod = html.unescape(m.group(4))
            en_bloques = {w: en_cod[i0:f0] for w, i0, f0 in W.bloques_widget(en_cod)}
            for w, ini, fin in reversed(W.bloques_widget(cod)):
                if w in W.PERSONA:
                    cod = cod[:ini] + W.PERSONA[w] + cod[fin:]; cambios['persona'] += 1; continue
                nuevo = W.aplicar_pronombres(w, en_bloques.get(w, cod[ini:fin]))
                if nuevo is not None:
                    cod = cod[:ini] + nuevo + cod[fin:]; cambios['pron'] += 1
        # pulido de diálogos ("Hola," <<he>> dice -> "Hola", dice), también en widgets (solo toca diálogo entre comillas)
        cod, cp = PU.pulir(cod)
        if any(cp): cambios['pulido'] = cambios.get('pulido', 0) + 1
        # último paso: reemplazos sobre el texto YA terminado del pasaje (finales_es.json), para bloques que el diccionario
        # y las cadenas de código dejaron a medias (mensajes del armario en Widgets Outfits)
        for en_f, es_f in list(FINALES.get(nombre, {}).items()) + list(FINALES.get('*', {}).items()):
            if en_f in cod: cod = cod.replace(en_f, es_f); cambios['finales'] = cambios.get('finales', 0) + 1
        return m.group(1) + html.escape(cod, quote=False) + '</tw-passagedata>'
    s2 = re.sub(r'(<tw-passagedata pid="\d+" name="([^"]*)" tags="([^"]*)"[^>]*>)(.*?)</tw-passagedata>', sub, s, flags=re.S)
    # pasaje nuevo con los widgets de concordancia
    maxpid = max(int(x) for x in re.findall(r'<tw-passagedata pid="(\d+)"', s2))
    nuevo = f'<tw-passagedata pid="{maxpid+1}" name="Widgets Espanol" tags="widget" position="0,0" size="100,100">{html.escape(W.pasaje_nuevo(), quote=False)}</tw-passagedata>'
    s2 = s2.replace('</tw-storydata>', nuevo + '</tw-storydata>', 1)
    # funciones de apoyo al final del script del juego
    adj = json.load(open(M / 'adjetivos_personas.json', encoding='utf-8'))
    ropa0 = json.load(open(RAIZ / 'armado' / 'motor' / 'ropa.json', encoding='utf-8'))
    js = (M / 'es_setup.js').read_text(encoding='utf-8').replace('__ADJETIVOS__', json.dumps(adj, ensure_ascii=False)) \
        .replace('__PRENDAS__', json.dumps(ropa0['prendas'], ensure_ascii=False)) \
        .replace('__COLORES__', json.dumps(ropa0.get('colores', {}), ensure_ascii=False)).replace('__ESTADOS__', json.dumps(ropa0.get('estados', {}), ensure_ascii=False))
    if (M / 'ropa_npc_es.js').exists():   # ropa de los PNJ (combate, captions): después de es_setup.js
        js += '\n' + (M / 'ropa_npc_es.js').read_text(encoding='utf-8')
    i = s2.find('id="twine-user-script"'); j = s2.find('</script>', i)
    k = s2.find('>', i) + 1
    # cadenas visibles del JavaScript del juego (marcadas por Codex como javascript-display)
    import reensamblar as RE
    d = RE.diccionario()
    _atoms = RAIZ / 'extraido' / 'Proyecto' / 'work' / 'v6-atoms.json'
    vis = {x['text'] for x in json.load(open(_atoms, encoding='utf-8'))
           if 'javascript-display' in x.get('kinds', []) and __import__('os').environ.get('CON_JS')} if _atoms.exists() and __import__('os').environ.get('CON_JS') else set()
    cuerpo = s2[k:j]; nlit = 0  # el script va sin escapar dentro de <script>
    def lit(m):
        nonlocal nlit
        q, txt = m.group(1), m.group(2)
        if txt not in vis or (q == '`' and '${' in txt): return m.group(0)
        antes = cuerpo[max(0, m.start() - 40):m.start()]; despues = cuerpo[m.end():m.end() + 3]
        # claves, casos y comparaciones: el código depende del texto exacto
        if re.match(r'\s*:(?!:)', despues) or re.search(r'(case\s*|\[\s*|[=!]==?\s*|\.(includes|indexOf|has|get|startsWith|endsWith|some|find)\(\s*|\bin\s*)$', antes): return m.group(0)
        if re.match(r'\s*(===?|!==?|\bin\b|\])', despues): return m.group(0)
        es = d.get(txt)
        if not es or es == txt: return m.group(0)
        nlit += 1
        return q + es.replace('\\', '\\\\').replace(q, '\\' + q) + q
    cuerpo = re.sub(r'(["\'`])((?:\\.|(?!\1)[^\\\n])*?)\1', lit, cuerpo)
    cambios['js'] = nlit
    # textos visibles del JavaScript traducidos a mano (js_manual.json): valores text:/hint: dentro de un objeto concreto
    # (nunca en todo el script: "flowers" o "masks" pueden ser claves en otro lado) y salidas `output = "..."`
    if (M / 'js_manual.json').exists():
        JM = json.load(open(M / 'js_manual.json', encoding='utf-8'))
        def jsq(t): return t.replace('\\', '\\\\').replace('"', '\\"')
        for ancla, tabla in JM.get('bloques', {}).items():
            a = cuerpo.find(ancla)
            if a < 0: print('  (js_manual) no encontré', ancla); continue
            b, prof = a + len(ancla), 1
            while prof and b < len(cuerpo):
                prof += {'{': 1, '}': -1}.get(cuerpo[b], 0); b += 1
            blq = re.sub(r'\b(text|hint):\s*"((?:[^"\\]|\\.)*)"',
                         lambda mm: f'{mm.group(1)}: "{jsq(tabla[mm.group(2)])}"' if mm.group(2) in tabla else mm.group(0), cuerpo[a:b])
            cambios['js_manual'] = cambios.get('js_manual', 0) + sum(1 for t in re.findall(r'\b(?:text|hint):\s*"((?:[^"\\]|\\.)*)"', cuerpo[a:b]) if t in tabla)
            cuerpo = cuerpo[:a] + blq + cuerpo[b:]
        for en, es in JM.get('salidas', {}).items():
            cuerpo = cuerpo.replace(f'output = "{en}";', f'output = "{jsq(es)}";')
        # literales exactos "..." dentro de una función/objeto concreto (desde el ancla hasta cerrar su llave)
        for ancla, tabla in JM.get('literales', {}).items():
            a = cuerpo.find(ancla)
            if a < 0: print('  (js_manual) no encontré', ancla); continue
            b, prof = a + len(ancla), 1
            par = {'[': 1, ']': -1} if ancla.rstrip().endswith('[') else {'{': 1, '}': -1}   # ancla de arreglo: "const events = ["
            while prof and b < len(cuerpo):
                prof += par.get(cuerpo[b], 0); b += 1
            blq = cuerpo[a:b]
            for en, es in tabla.items():
                if en.startswith(('`', "'")):   # plantilla `...${...}...` completa: se reemplaza tal cual (es ya trae sus comillas `)
                    n0 = blq.count(en); blq = blq.replace(en, es)
                else:
                    n0 = blq.count(f'"{en}"'); blq = blq.replace(f'"{en}"', f'"{jsq(es)}"')
                cambios['js_manual'] = cambios.get('js_manual', 0) + n0
            cuerpo = cuerpo[:a] + blq + cuerpo[b:]
    # cadenas visibles dentro del JavaScript del juego (buscar_ingles_codigo.py + Qwen, etapa 10)
    import codigo_es as CE
    cuerpo, n_cod = CE.aplicar(cuerpo, CODIGO.get('[JavaScript del juego]', {}), lambda s: L.venirse(L.ustedes(CL.latam(s))))
    cambios['codigo_js'] = cambios.get('codigo_js', 0) + n_cod
    # descripciones de ropa/objetos traducidas por Qwen (etapa 5, hacer_descripciones.py): solo valores description: "..."
    def desc(mm):
        en = mm.group(1).replace("\\'", "'")
        es = lin.get(en)
        if not isinstance(es, str) or es == en or vetadas.get(en) == es or ('<<' in es) != ('<<' in en) or '\n' in es: return mm.group(0)
        if not re.search(r'[áéíóúñ¿¡]|\b(el|la|los|las|un|una|de|con|y|para|tu|tus|su)\b', es): return mm.group(0)
        cambios['descripciones'] = cambios.get('descripciones', 0) + 1
        return 'description: "' + jsq(L.venirse(L.ustedes(CL.latam(es)))) + '"'
    cuerpo = re.sub(r'\bdescription:\s*"((?:[^"\\]|\\.)*)"', desc, cuerpo)
    # textos del motor SugarCube (ventana de partidas, avisos): l10n_es.json -> l10nStrings, al final del script del juego
    if (M / 'l10n_es.json').exists():
        L10 = {k_: v for k_, v in json.load(open(M / 'l10n_es.json', encoding='utf-8')).items() if k_ != '_nota'}
        cuerpo += '\n/* traducción: textos del motor */\ntry { Object.assign(l10nStrings, ' + json.dumps(L10, ensure_ascii=False) + '); } catch (e) {}\n'
        cambios['l10n'] = len(L10)
    s2 = s2[:k] + cuerpo + s2[j:]
    i = s2.find('id="twine-user-script"'); j = s2.find('</script>', i)
    s2 = s2[:j] + '\n' + js + '\n' + s2[j:]
    # traductor mínimo de respaldo (coincidencias exactas) para textos armados en JavaScript/variables
    resp = {}
    for t in RE.DISPLAY:
        if t in d and d[t] != t and len(t) < 160: resp[t] = d[t]
    P = RAIZ / 'armado' / 'plantillas'
    for f in ['manual_es.json', 'prendas_cap_es.json', 'logros_es.json']:
        if (P / f).exists(): resp.update(json.load(open(P / f, encoding='utf-8')))
    ropa = json.load(open(RAIZ / 'armado' / 'motor' / 'ropa.json', encoding='utf-8'))
    for en, v in ropa['prendas'].items(): resp.setdefault(en, v[0])
    # acciones de combate (acciones.py + Qwen): sin huecos van al diccionario exacto; con huecos, como plantillas
    acc = []
    if (M / 'salida' / 'acciones_es.json').exists():
        tr = json.load(open(M / 'salida' / 'acciones_es.json', encoding='utf-8'))
        for x in json.load(open(M / 'salida' / 'acciones.json', encoding='utf-8')):
            es = tr.get(x['en'])
            if not es: continue
            if not x['exprs']: resp[x['en']] = es; continue   # revisadas a mano: mandan sobre el diccionario
            tipos = ['pos' if re.search(r'pronouns\.(his|their|hers|theirs)$', e) else 'obj' if re.search(r'pronouns\.(him|them)$|^_pron$', e) else 'txt' for e in x['exprs']]
            # los huecos "txt" deben seguir en la traducción; los "pos" se pueden omitir
            if any(t == 'txt' and '{%d}' % i not in es for i, t in enumerate(tipos)): continue
            # posesivo de la otra persona: en español siempre "su" (el hueco queda vacío en pantalla)
            for i, t in enumerate(tipos):
                if t == 'pos':
                    h = '{%d}' % i
                    es = re.sub(r'\b(su|sus) ' + re.escape(h), r'\1' + h, es)
                    if not re.search(r'\bsus?' + re.escape(h), es): es = es.replace(h, 'su' + h)
            acc.append({'en': x['en'], 'es': es, 'tipos': tipos})
        acc.sort(key=lambda a: -len(a['en']))
    cambios['acciones'] = len(acc)
    # juguetes que usan los PNJ en combate ($NPCList[n].lefttool/righttool): el código los compara en inglés, así que se
    # traducen solo en pantalla. Masculinos a propósito: la narración dice "con el {juguete}".
    resp.update({'dildo': 'consolador', 'length of anal beads': 'rosario de bolas anales', 'riding crop': 'fuete',
                 'flog': 'látigo de tiras', 'stroker': 'masturbador', 'vibrator': 'vibrador', 'bullet vibe': 'huevo vibrador'})
    # textos mostrados tal cual traducidos a mano (nombres de peinados del espejo): mandan sobre el diccionario
    if (M / 'pantalla_manual.json').exists():
        resp.update({k: v for k, v in json.load(open(M / 'pantalla_manual.json', encoding='utf-8')).items() if not k.startswith('_')})
    # vocabulario latino también en el respaldo en pantalla y en las acciones de combate (polla -> verga, etc.)
    resp = {k: L.venirse(L.ustedes(CL.latam(v))) if isinstance(v, str) else v for k, v in resp.items()}
    for a in acc: a['es'] = L.venirse(L.ustedes(CL.latam(a['es'])))
    rt = (M / 'es_runtime.js').read_text(encoding='utf-8').replace('__RESPALDO__', json.dumps(resp, ensure_ascii=False)).replace('__ACCIONES__', json.dumps(acc, ensure_ascii=False))
    s2 = s2.replace('</body>', '<script>' + rt + '</script></body>', 1)
    cambios['respaldo'] = len(resp)
    SAL.write_text(s2, encoding='utf-8', newline='')
    # el JavaScript del juego tiene que seguir compilando (Node: node --check); si no, se avisa en grande
    import subprocess, tempfile, shutil
    node = shutil.which('node') or r'C:\Program Files\nodejs\node.exe'
    mjs = re.search(r'<script[^>]*id="twine-user-script"[^>]*>(.*?)</script>', s2, re.S)
    if mjs and Path(node).exists():
        with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False, encoding='utf-8') as tf: tf.write(mjs.group(1))
        r = subprocess.run([node, '--check', tf.name], capture_output=True, text=True, encoding='utf-8', errors='replace')
        print('JavaScript del juego (node --check):', 'OK' if r.returncode == 0 else '¡¡ERROR!!\n' + r.stderr[-800:])
        Path(tf.name).unlink(missing_ok=True)
        # y el código dentro de los pasajes: bloques <<script>>/<<twinescript>> y expresiones de macros que cambiaron
        import node_pasajes as NP
        if NP.revisar(ORIG, SAL) or NP.revisar_macros(ORIG, SAL): print('¡¡ERROR!! código de pasajes roto (ver arriba)')
    print('listo', SAL, cambios, f'{SAL.stat().st_size/1e6:.1f} MB')

if __name__ == '__main__':
    main()

"""¿La línea es solo código (macros abiertas en varias líneas, objetos JS) sin texto visible que traducir?"""
import re
def visible(s):
    s = re.sub(r'/\*.*?\*/|<!--.*?-->', ' ', s)
    s = re.sub(r'<<.*?>>', ' ', s)
    s = re.sub(r'<<.*$', ' ', s)          # macro abierta que sigue en la línea siguiente
    s = re.sub(r'^[^<]*?>>', ' ', s)        # cola de una macro que empezó en una línea anterior
    s = re.sub(r'\[\[([^\]|]*)\|[^\]]*\]\]', r'\1', s)
    return re.sub(r'<[^>]+>', ' ', s)
def solo_codigo(s):
    return len(re.findall(r'[A-Za-z]{2,}', visible(s))) < 2
def codigo_igual(en, es):
    """Las partes de código que no son macros completas (macro abierta al final, cola al inicio) deben quedar idénticas."""
    a = re.search(r'<<(?!.*>>).*$', en); b = re.search(r'^[^<]*?>>', en)
    if a and not es.rstrip().endswith(a.group(0).rstrip()): return False
    if b and not es.lstrip().startswith(b.group(0).lstrip()): return False
    return True
def literales_ok(en, es):
    """Elementos de listas de código (`"texto"`, / "texto",): las comillas, comillas invertidas, corchetes y comas de
    los bordes deben quedar iguales (si no, se rompe el arreglo de JavaScript)."""
    lead = lambda s: re.match(r'^\s*([`"\[({]*)', s).group(1)
    trail = lambda s: re.search(r'([`"\])},;]*)\s*$', s).group(1)
    if not (re.match(r'^\s*`', en) or re.search(r'[`"]\s*[,\]]\s*$', en)): return True
    return lead(en) == lead(es) and trail(en) == trail(es) and en.count('`') == es.count('`')
NOMBRES = {'Robin', 'Whitney', 'Kylar', 'Sydney', 'Eden', 'Alex', 'Avery', 'Bailey', 'Remy', 'Harper', 'Leighton', 'River',
           'Winter', 'Mason', 'Jordan', 'Briar', 'Landry', 'Niki', 'Quinn', 'Sam', 'Charlie', 'Darryl', 'Gwylan', 'Morgan',
           'Wren', 'Jasper', 'Doren', 'Sirris', 'Cass', 'Zephyr', 'Mickey'}
def nombres_ok(en, es):
    """Qwen a veces traduce nombres propios (Winter -> "el invierno"): cada nombre del texto inglés debe seguir en el español."""
    t = lambda s: re.sub(r'<<.*?>>|<[^>]+>', ' ', s)
    return all(n in t(es) for n in set(re.findall(r'\b[A-Z][a-z]+\b', t(en))) & NOMBRES)
_JS = re.compile(r'^\s*(?:if|for|while|switch)\s*\(|^\s*(?:return|let|const|var|throw)\s+\S.*(?:;|=|\{)\s*$|^\s*(?:function\b|case\s+["\d\w]+\s*:|else\s*\{|\}\s*else)|=>|[)\]\d]\s*;\s*$|\)\s*\{\s*$|^\s*[{}\]]|^\s*\w+\s*:\s*(?:[{\[]|(["`\'])(?:(?!\1).)*\1\s*[,}]?\s*$)|"\w+"\s*:|\b\w+\s*:\s*"[^"]*"\s*,\s*\w+\s*:|"\s*\+\s*[\w(]|[\w)]\s*\+\s*"|\+\s*$|\bnew\s+[A-Z]\w*\(|\btypeof\s')
def es_js(l):
    """Línea de JavaScript (dentro de <<script>> o de un objeto) sin macros: no se traduce entera."""
    return '<<' not in l and bool(_JS.search(l))
_LOGICA = re.compile(r'<<(if|elseif|run|switch|case|for|unset|script)\b')
def lineas_logica(lineas):
    """Índices de las líneas que están DENTRO de una macro de lógica partida en varias líneas
    (<<if $x and\n $y>>, <<run ...\n...>>): todo es código, se deja igual al original. <<set>>/<<print>> de listas no
    entran (sus elementos suelen ser diálogos que sí se traducen)."""
    dentro, abierta, out = 0, False, set()
    for i, l in enumerate(lineas):
        if abierta: out.add(i)
        j = 0
        while j < len(l):
            if l.startswith('<<', j):
                if not abierta and dentro == 0: tipo_logica = bool(_LOGICA.match(l, j))
                dentro += 1; j += 2
                if dentro == 1: abierta = tipo_logica
                continue
            if l.startswith('>>', j) and dentro:
                dentro -= 1; j += 2
                if dentro == 0: abierta = False
                continue
            j += 1
        if abierta: out.add(i)
    return out
def macros_multilinea(t):
    """[(inicio, fin)] de cada macro <<...>> (no de cierre) que abarca varias líneas, con anidamiento de << >>."""
    out, i = [], 0
    while True:
        i = t.find('<<', i)
        if i < 0: return out
        if t.startswith('<</', i): i += 3; continue
        prof, j = 0, i
        while j < len(t):
            if t.startswith('<<', j): prof += 1; j += 2; continue
            if t.startswith('>>', j):
                prof -= 1; j += 2
                if prof == 0: break
                continue
            j += 1
        if '\n' in t[i:j]: out.append((i, j)); i = j
        else: i += 2
def esqueleto_js(s):
    """El código sin el contenido de sus cadenas "..." y `...` (lo que sí se puede traducir)."""
    s = re.sub(r'"(?:[^"\\\n]|\\.)*"', '""', s)
    s = re.sub(r'`(?:[^`\\]|\\.)*`', '``', s)
    return re.sub(r'\s+', ' ', s).strip()
def marcas_ok(en, es):
    """Qwen a veces escribe "<<</if>>" o ">>>": se exige que no aparezcan más que en el inglés y que las etiquetas de
    cierre (<</if>>, <</link>>, <</span>>...) sean las mismas, en la misma cantidad."""
    for tok in ('<<<', '>>>'):
        if es.count(tok) > en.count(tok): return False
    cierre = lambda s: sorted(re.findall(r'<</\w+>>', s))
    return cierre(en) == cierre(es)
_MLOG = re.compile(r'<<(?:if|elseif|set|run|unset|switch|case|for|script|addinlineevent)\b[^>]*>>')
def logica_igual(en, es):
    """El contenido de las macros de lógica de una línea (<<if $x is "a" or ...>>, <<set ...>>) debe ser idéntico al inglés:
    Qwen a veces traduce is/or/and dentro de la condición."""
    return _MLOG.findall(en) == _MLOG.findall(es)

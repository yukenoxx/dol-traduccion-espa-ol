"""Coloca en el código (JavaScript del juego y macros de los pasajes) las traducciones de las cadenas visibles
que buscó buscar_ingles_codigo.py y tradujo Qwen (salida/codigo_qwen.json -> salida/lineas_es.json).
Solo reemplaza la cadena completa entre sus comillas, y nunca cuando es clave de objeto o parte de una comparación."""
import re, json
from pathlib import Path
M = Path(__file__).parent

# "[" pegado a la cadena es un índice (obj["clave"]); "[" y salto de línea es una lista de textos
ANTES = re.compile(r'(?:(?:===?|!==?|\bis|\bisnot|case|includes\(|indexOf\(|\bin)\s*|\[ ?)$')
DESPUES = re.compile(r'^\s*(?:===?|!==?|\bis\b|:(?!:)|\])')

def _ok(en, es, q):
    """La traducción cabe en la misma cadena: sin saltos de línea, mismas macros/variables/${...}, comillas escapables."""
    if not isinstance(es, str) or not es.strip() or es == en or '\n' in es: return False
    if sorted(re.findall(r'\$\{[^}]*\}', en)) != sorted(re.findall(r'\$\{[^}]*\}', es)): return False
    # las macros de concordancia en español (<<po>>, <<o>>, <<un>>, <<lo>>...) se pueden agregar
    CONC = re.compile(r'<<[a-zA-Z_]*(?:o|un|Un|el|El|lo|Lo|al|del)(?: [^<>]*)?>>')
    if sorted(re.findall(r'<<[^<>]*>>', en)) != sorted(m for m in re.findall(r'<<[^<>]*>>', es) if not (CONC.fullmatch(m) and m not in en)): return False
    if sorted(re.findall(r'</?\w+[^<>]*>', re.sub(r'<<[^<>]*>>', '', en))) != sorted(re.findall(r'</?\w+[^<>]*>', re.sub(r'<<[^<>]*>>', '', es))): return False
    if sorted(re.findall(r'(?<![\w<])[$_][A-Za-z]\w*(?:\.\w+)*', re.sub(r'<<[^<>]*>>|\$\{[^}]*\}', '', en))) != \
       sorted(re.findall(r'(?<![\w<])[$_][A-Za-z]\w*(?:\.\w+)*', re.sub(r'<<[^<>]*>>|\$\{[^}]*\}', '', es))): return False
    if q == '`' and '`' in es: return False
    if '\\' in es and '\\' not in en: return False
    return True

def _escapar(es, en, q):
    if q == '`': return es
    # las comillas del mismo tipo dentro de la cadena van escapadas, como en el original
    es = es.replace('\\' + q, q).replace(q, '\\' + q)
    return es

def cargar(lin, vetadas):
    """{zona: {inglés: español}} con las traducciones válidas."""
    zonas = {}
    todos = []
    for nom in ('codigo_qwen.json', 'codigo_qwen2.json'):   # 2 = última tanda (preparar_ultima_tanda.py)
        p = M / 'salida' / nom
        if p.exists(): todos += json.load(open(p, encoding='utf-8'))
    for x in todos:
        es = lin.get(x['en'])
        if es is None or vetadas.get(x['en']) == es: continue
        zonas.setdefault(x['p'], {})[x['en']] = es
    return zonas

def aplicar(cod, tabla, latin=lambda s: s):
    n = 0
    for en, es in tabla.items():
        for q in '"\'`':
            lit = q + en + q
            if lit not in cod or not _ok(en, es, q): continue
            nuevo = q + _escapar(latin(es), en, q) + q
            partes, i, ult = [], cod.find(lit), 0
            while i >= 0:
                # bordes de una cadena de verdad (con plantillas `...${`...`}...` anidadas, una comilla puede ser el
                # cierre de otra cadena): antes "(", ",", "=", ":", "?", "[", "+", "return" o inicio de línea; después
                # ")", ",", ";", ":", "]", "+", "}" o fin de línea
                antes_ok = re.search(r'(?:^|[(,=:?\[+{\n]|\breturn|\bto|>>|<<\w+)\s*$', cod[max(0, i - 30):i])
                despues_ok = re.match(r'\s*(?:$|[),;:\]+}]|>>|\n)', cod[i + len(lit):i + len(lit) + 5])
                if antes_ok and despues_ok and not ANTES.search(cod[max(0, i - 25):i]) and not DESPUES.match(cod[i + len(lit):i + len(lit) + 10]):
                    partes.append(cod[ult:i]); partes.append(nuevo); ult = i + len(lit); n += 1
                i = cod.find(lit, i + len(lit))
            partes.append(cod[ult:]); cod = ''.join(partes)
    return cod, n

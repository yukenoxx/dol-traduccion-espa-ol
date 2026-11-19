"""Motor nuevo — paso 1: rearmar el código de cada pasaje en español con el diccionario actual.
Parte cada pasaje en trozos de sintaxis (macros <<...>>, HTML, comentarios) y trozos de texto; cada texto se
busca en el diccionario revisado (revisor.db + plantillas/forzar.json + manual_es.json) y se reemplaza
conservando los espacios. Los enlaces [[texto|destino]] traducen solo el texto.
Salida: motor_nuevo/salida/pasajes_es.json {nombre: código en español} y un informe de cobertura."""
import re, html, json, sqlite3, collections, sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent
ORIG = RAIZ / 'extraido' / 'Proyecto' / 'work' / 'original.html'
OUT = RAIZ / 'motor_nuevo' / 'salida'; OUT.mkdir(exist_ok=True)

DISPLAY = set()
DATOS = RAIZ / 'datos'   # exportaciones para el repositorio (sin la base de Codex ni el juego DoLPlus)
def cargar_display():
    """Textos que Codex marcó como visibles dentro de macros o JavaScript."""
    if (DATOS / 'display.json').exists():
        DISPLAY.update(json.load(open(DATOS / 'display.json', encoding='utf-8'))); return
    a = json.load(open(RAIZ / 'extraido' / 'Proyecto' / 'work' / 'v6-atoms.json', encoding='utf-8'))
    for x in a:
        if set(x.get('kinds', [])) & {'printed', 'display-assignment', 'display-argument', 'javascript-display'}:
            DISPLAY.add(x['text'])

def diccionario():
    if not DISPLAY: cargar_display()
    if (DATOS / 'diccionario.json').exists():
        return json.load(open(DATOS / 'diccionario.json', encoding='utf-8'))
    d = {}
    c = sqlite3.connect(RAIZ / 'revisor' / 'revisor.db')
    for en, es in c.execute('select en,es from entries where es is not null'):
        d[en] = es
    # trozos que faltaban, traducidos por Qwen en el motor nuevo (solo si conservan los saltos de línea)
    nuevos = RAIZ / 'motor_nuevo' / 'salida' / 'faltan_es.json'
    if nuevos.exists():
        for en, es in json.load(open(nuevos, encoding='utf-8')).items():
            if en not in d and en.count('\n') == es.count('\n') and len(es) > 0.45 * len(en):
                d[en] = es
    for f in ['manual_es.json', 'forzar.json']:
        d.update(json.load(open(RAIZ / 'armado' / 'plantillas' / f, encoding='utf-8')))
    return d

SINTAXIS = re.compile(r'(<<.*?>>|<[^<>]+>|/\*.*?\*/|/%.*?%/|<!--.*?-->|\[\[.*?\]\]|\$[\w.\[\]"\']+|\b_[A-Za-z]\w*(?:\.\w+)*)', re.S)
ENLACE = re.compile(r'^\[\[(.*?)(\|.*|->.*)?\]\]$', re.S)

def traducir_texto(t, d, est):
    """t = texto entre sintaxis. Devuelve la traducción conservando espacios de los bordes."""
    m = re.match(r'^(\s*)(.*?)(\s*)$', t, re.S)
    a, nucleo, b = m.groups()
    if not re.search(r'[A-Za-z]{2,}', nucleo):
        return t
    pal = len(re.findall(r"[A-Za-z][A-Za-z']*", nucleo))
    est['pal'] += pal
    es = d.get(nucleo)
    if es is None:
        # muchas líneas traen varias frases; se prueba frase por frase
        partes = [p for p in re.split(r'(?:(?<=[.!?])|(?<=[.!?]["”]))\s+(?=["“]?[A-Z])', nucleo) if p]
        if len(partes) > 1 and all(p in d for p in partes):
            es = ' '.join(d[p] for p in partes)
    if es is None:
        est['falta'] += pal; est['faltan'][nucleo] += 1
        return t
    est['ok'] += pal
    return a + es + b

def macros(cuerpo):
    """Separa el código en bloques <<...>> (respetando << >> anidados y comillas) y el resto."""
    out, i, n, ini = [], 0, len(cuerpo), 0
    while i < n:
        if cuerpo.startswith('<<', i):
            if ini < i: out.append((False, cuerpo[ini:i]))
            j, prof, q = i + 2, 1, None
            while j < n and prof:
                ch = cuerpo[j]
                if q:
                    if ch == '\\': j += 1
                    elif ch == q: q = None
                elif ch in '"\'`': q = ch
                elif cuerpo.startswith('<<', j): prof += 1; j += 1
                elif cuerpo.startswith('>>', j): prof -= 1; j += 1
                j += 1
            out.append((True, cuerpo[i:j])); i = ini = j
        else:
            i += 1
    if ini < n: out.append((False, cuerpo[ini:]))
    return out

def buscar(t, d):
    """Busca un texto visible de enlace/botón; prueba también sin la duración final "(0:20)"."""
    if t in d: return d[t]
    m = re.match(r'^(.*?\S)(\s*\(\d+:\d+\))$', t, re.S)
    if m and m.group(1) in d: return d[m.group(1)] + m.group(2)
    return None

LINK_MAC = re.compile(r'^<<(link|button|linkreplace|linkappend|linkprepend|note|actionstentacleadvcheckbox|radiobutton|checkbox|textbox)\b', re.I)

def macro_es(trozo, d, est):
    """Traduce el texto visible dentro de una macro: [[texto|destino]] y el primer "texto" de <<link>>/<<button>>/<<note>>."""
    def enlace(m):
        txt, dest = m.group(1), m.group(2)
        if re.search(r'[<$`]', txt) or not re.search(r'[A-Za-z]{2}', txt): return m.group(0)
        es = buscar(txt, d)
        if es is None: est['mac_falta'] += 1; return m.group(0)
        est['mac_ok'] += 1
        return '[[' + es + (dest if dest else '|' + txt) + ']]'
    nuevo = re.sub(r'\[\[([^\]|]*?)(\|[^\]]*|->[^\]]*)?\]\]', enlace, trozo)
    # cadenas que se muestran en pantalla dentro de <<set>>/<<print>>/<<=>> (Codex las marcó como "display")
    # solo <<print "texto">> / <<= "texto">>: en <<set>> el juego usa las cadenas también como claves internas
    if DISPLAY and re.match(r'^<<(print|=|-)\s*["\']', nuevo):
        def disp(m):
            q, txt = m.group(1), m.group(2)
            if txt not in DISPLAY: return m.group(0)
            es = d.get(txt)
            if es is None or es == txt: return m.group(0)
            est['mac_ok'] += 1
            return q + es.replace('\\', '\\\\').replace(q, '\\' + q) + q
        nuevo = re.sub(r'(["\'])((?:\\.|(?!\1).)*?)\1', disp, nuevo)
    if LINK_MAC.match(nuevo):
        def cadena(m):
            pre, q, txt = m.group(1), m.group(2), m.group(3)
            if not re.search(r'[A-Za-z]{2}', txt) or '$' in txt or '_' in txt and q == '`': return m.group(0)
            es = buscar(txt, d)
            if es is None: est['mac_falta'] += 1; return m.group(0)
            est['mac_ok'] += 1
            return pre + q + es.replace(q, '\\' + q) + q
        nuevo = re.sub(r'^(<<\w+\s+)(["\'`])((?:\\.|(?!\2).)*?)\2', cadena, nuevo, count=1)
    return nuevo

def pasaje_es(cuerpo, d, est):
    out = []
    for es_macro, trozo in macros(cuerpo):
        if es_macro:
            out.append(macro_es(trozo, d, est)); continue
        out.append(pasaje_texto(trozo, d, est))
    return ''.join(out)

def pasaje_texto(cuerpo, d, est):
    out = []
    for tok in SINTAXIS.split(cuerpo):
        if not tok: continue
        if SINTAXIS.fullmatch(tok):
            m = ENLACE.match(tok)
            if m and m.group(2) and m.group(2).startswith('|'):
                out.append('[[' + traducir_texto(m.group(1), d, est) + m.group(2) + ']]')
            else:
                out.append(tok)
        else:
            out.append(traducir_texto(tok, d, est))
    return ''.join(out)

if __name__ == '__main__':
    d = diccionario()
    s = ORIG.read_text(encoding='utf-8')
    pas = re.findall(r'<tw-passagedata pid="\d+" name="([^"]*)" tags="([^"]*)"[^>]*>(.*?)</tw-passagedata>', s, re.S)
    est = {'pal': 0, 'ok': 0, 'falta': 0, 'faltan': collections.Counter(), 'mac_ok': 0, 'mac_falta': 0}
    res = {}
    for name, tags, body in pas:
        res[html.unescape(name)] = pasaje_es(html.unescape(body), d, est)
    json.dump(res, open(OUT / 'pasajes_es.json', 'w', encoding='utf-8'), ensure_ascii=False)
    print(f"palabras {est['pal']}, traducidas {est['ok']} ({100*est['ok']/est['pal']:.1f} %), faltan {est['falta']}")
    print('trozos distintos sin traducción:', len(est['faltan']), '| enlaces/botones traducidos', est['mac_ok'], 'sin traducción', est['mac_falta'])
    for t, n in est['faltan'].most_common(25): print(n, repr(t[:120]))
    json.dump(est['faltan'].most_common(), open(OUT / 'faltan.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

"""Busca texto en inglés que el jugador ve pero que está dentro de código (y por eso Qwen no lo tradujo):
cadenas '...', "..." y `...` del JavaScript del juego (twine-user-script) y de los pasajes (<<script>>, <<set>>, <<print>>,
argumentos de macros). Descarta claves, comparaciones, mensajes de consola/errores y lo que ya traduce el respaldo
en pantalla (es_runtime). Uso: python buscar_ingles_codigo.py <armado.html> [salida.json]"""
import re, html, json, sys, collections
sys.stdout.reconfigure(encoding='utf-8')
from pathlib import Path
M = Path(__file__).parent
ING = set(json.load(open(M.parent / 'extraido' / 'JUEGO' / 'DoLPlus' / '_pruebas' / 'ingles.json', encoding='utf-8')))
ES = re.compile(r'[áéíóúñ¿¡]|\b(el|la|los|las|que|de|del|tu|tus|su|sus|con|para|por|una|un|es|se|te|y)\b')

def ingles(t):
    v = re.sub(r'<<[^>]*>>|<[^>]+>|\$\{[^}]*\}|\$[\w.]+|_\w+', ' ', t)
    w = re.findall(r"[A-Za-z']{2,}", v)
    if len(w) < 3 or ES.search(v): return False
    return sum(x.lower().strip("'") in ING for x in w) / len(w) >= 0.7

CADENA = re.compile(r"""(?P<q>['"`])(?P<t>(?:\\.|(?!(?P=q))[^\\\n])*)(?P=q)""")
def contexto_codigo(antes, despues):
    a = antes[-40:]; d = despues[:12]
    if re.match(r'\s*:(?!:)', d): return True                                   # clave de objeto
    if re.search(r'(case\s*|[=!]==?\s*|\b(is|isnot|eq|neq)\s*|\.(includes|indexOf|has|get|startsWith|endsWith|some|find|set|push|delete)\(\s*|\bin\s*|\[\s*)$', a) and not re.search(r'\.push\(\s*$', a): return True
    if re.match(r'\s*(===?|!==?|\bin\b|\]|\bis\b)', d): return True
    if re.search(r'(console\.\w+|throw new \w+|Errors\.report|alert|new Error|debug\w*)\(\s*$', a): return True
    return False

def main():
    f = sys.argv[1]
    t = open(f, encoding='utf-8').read()
    resp = {}
    m = re.search(r'const D = new Map\(Object\.entries\((\{.*?\})\)\);', t, re.S)
    if m:
        try: resp = json.loads(m.group(1))
        except Exception: resp = {}
    zonas = []
    us = re.search(r'<script[^>]*id="twine-user-script"[^>]*>(.*?)</script>', t, re.S)
    if us: zonas.append(('[JavaScript del juego]', us.group(1)))
    for mm in re.finditer(r'<tw-passagedata[^>]*name="([^"]*)"[^>]*>(.*?)</tw-passagedata>', t, re.S):
        zonas.append((html.unescape(mm.group(1)), html.unescape(mm.group(2))))
    halla = []
    for nombre, cod in zonas:
        if re.search(r'Debug|Cheat|Changelog|Credits|Twine', nombre, re.I): continue
        es_js = nombre.startswith('[')
        for mm in CADENA.finditer(cod):
            s = mm.group('t')
            if not ingles(s): continue
            if not es_js:
                # en pasajes, solo cadenas dentro de macros (<<...>>) o de <<script>>; el texto normal ya lo ve Qwen
                ini = cod.rfind('<<', 0, mm.start()); fin = cod.rfind('>>', 0, mm.start())
                dentro_macro = ini > fin
                sc = cod.rfind('<<script>>', 0, mm.start()) > cod.rfind('<</script>>', 0, mm.start()) or \
                     cod.rfind('<<twinescript>>', 0, mm.start()) > cod.rfind('<</twinescript>>', 0, mm.start())
                if not (dentro_macro or sc): continue
            if contexto_codigo(cod[:mm.start()], cod[mm.end():]): continue
            if s.strip() in resp: continue
            linea = cod[cod.rfind('\n', 0, mm.start()) + 1: cod.find('\n', mm.end())].strip()
            halla.append({'zona': nombre, 'texto': s, 'linea': linea[:300]})
    por = collections.Counter(h['zona'] for h in halla)
    print('cadenas en inglés dentro de código:', len(halla), '| únicas:', len(set(h['texto'] for h in halla)))
    for z, n in por.most_common(40): print(f'  {n:4}  {z}')
    if len(sys.argv) > 2:
        json.dump(halla, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

if __name__ == '__main__': main()

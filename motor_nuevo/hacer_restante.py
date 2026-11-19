"""Líneas que siguen en inglés en el armado (diálogos de widgets, elementos de listas <<print [..]>>, texto sin macros)
-> salida/restante.json para Qwen. Se excluyen: propiedades de objetos (clave: valor), condiciones/código, pasajes de
ajustes y trucos, y literales cortos (posibles claves). Uso: python hacer_restante.py"""
import re, html, json, sys, collections
sys.stdout.reconfigure(encoding='utf-8')
from pathlib import Path
import reensamblar as RE
from solo_codigo import visible, solo_codigo
M = Path(__file__).parent
ING = set(json.load(open(M.parent / 'extraido' / 'JUEGO' / 'DoLPlus' / '_pruebas' / 'ingles.json', encoding='utf-8')))
EXCL_PAS = re.compile(r'Settings|Cheat|Debug|Hairdressers Widgets|Credits|Changelog|Twine|Feats?$|Overlay', re.I)
def es_ingles(t):
    w = re.findall(r"[A-Za-z']{2,}", t)
    return len(w) >= 3 and sum(x.lower() in ING for x in w) / len(w) >= 0.6 and not re.search(r'[áéíóúñ¿¡]', t)
def main():
    d = RE.diccionario()
    # otro juego: python hacer_restante.py <original.html> <armado.html> <salida.json>
    f_o, f_n, f_s = (sys.argv[1:4] if len(sys.argv) == 4 else
                     (M.parent / 'extraido' / 'Proyecto' / 'work' / 'original.html', M.parent / 'extraido' / 'JUEGO' / 'DoLPlus' / '_motor_nuevo.html', M / 'salida' / 'restante.json'))
    n = open(f_n, encoding='utf-8').read()
    o = html.unescape(open(f_o, encoding='utf-8').read())
    orig = set(l.strip() for l in o.split('\n'))
    items, vistos, motivo = [], set(), collections.Counter()
    for name, tags, body in re.findall(r'<tw-passagedata pid="\d+" name="([^"]*)" tags="([^"]*)"[^>]*>(.*?)</tw-passagedata>', n, re.S):
        name = html.unescape(name)
        for l in html.unescape(body).split('\n'):
            l = l.strip()
            if l in vistos or not es_ingles(visible(l)): continue
            vistos.add(l)
            if l not in orig: motivo['no es línea original (ya traducida a medias)'] += 1; continue
            if EXCL_PAS.search(name): motivo['pasaje de ajustes/trucos'] += 1; continue
            if solo_codigo(l): motivo['solo código'] += 1; continue
            if re.match(r'^[\w$.\[\]"\']+\s*:\s*[{\["`\']', l) or re.search(r'\b\w+\s*:\s*["`\'][^"`\']*["`\']\s*,\s*\w+\s*:', l): motivo['propiedades de objeto'] += 1; continue
            if re.search(r'\.(includes|indexOf|startsWith|endsWith)\(|\b(is|isnot|===?|!==?)\s*["\']', visible(l)): motivo['comparación'] += 1; continue
            lits = re.findall(r'"([^"]*)"|`([^`]*)`', l)
            if lits and l.lstrip()[:1] in '"`' and l.rstrip().endswith((',', '"', '`', '",', '`,', '"]', '`]')) and not any(len(re.findall(r'[A-Za-z]{2,}', a or b)) >= 3 for a, b in lits):
                motivo['literal corto'] += 1; continue
            est = {'pal': 0, 'ok': 0, 'falta': 0, 'faltan': collections.Counter(), 'mac_ok': 0, 'mac_falta': 0}
            items.append({'p': name, 'en': l, 'es': RE.pasaje_es(l, d, est), 'falta': est['falta']})
    json.dump(items, open(f_s, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('para Qwen:', len(items), '| palabras:', sum(len(re.findall(r'[A-Za-z]{2,}', visible(x['en']))) for x in items), '| excluidas:', dict(motivo))
if __name__ == '__main__': main()

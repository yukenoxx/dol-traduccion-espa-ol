"""Auditoría de lo que Qwen va escribiendo (solo LEE salida/lineas_es.json; nunca lo modifica: lo reescribe la pasada).
Compara contra la foto de la revisión anterior (salida/auditoria_estado.json) y marca las líneas nuevas sospechosas de
"libre albedrío": texto agregado u omitido, nombres cambiados o perdidos, números distintos, inglés sin traducir,
español de España. Las marcadas van a salida/auditoria/<fecha>.json para revisarlas a mano; las que se confirman malas
se agregan a salida/vetadas.json ({inglés: versión vetada}) y armar_nuevo.py usa la versión anterior o el borrador.
Uso: python revisar_qwen.py [--todo] [--muestra N]"""
import json, re, sys, time, random
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
M = Path(__file__).parent; S = M / 'salida'
ING = set(json.load(open(M.parent / 'extraido' / 'JUEGO' / 'DoLPlus' / '_pruebas' / 'ingles.json', encoding='utf-8')))
# palabras que existen igual en ambos idiomas o son nombres de cosas del juego
NEUTRAS = {'a', 'no', 'me', 'he', 'come', 'son', 'sin', 'pan', 'mar', 'final', 'normal', 'total', 'local', 'animal', 'hotel', 'bar',
           'radio', 'piano', 'robin', 'whitney', 'kylar', 'sydney', 'eden', 'alex', 'avery', 'bailey', 'remy', 'harper', 'leighton',
           'river', 'winter', 'mason', 'jordan', 'briar', 'landry', 'niki', 'quinn', 'sam', 'charlie', 'darryl', 'gwylan', 'morgan',
           'wren', 'jasper', 'doren', 'sirris', 'cass', 'zephyr', 'ivory', 'wraith', 'black', 'wolf', 'great', 'hawk', 'ok', 'tv', 'dj'}

# nombres propios que deben conservarse tal cual (los nombres compuestos como Great Hawk se traducen)
NOMBRES = {'robin', 'whitney', 'kylar', 'sydney', 'eden', 'alex', 'avery', 'bailey', 'remy', 'harper', 'leighton', 'river', 'winter',
           'mason', 'jordan', 'briar', 'landry', 'niki', 'quinn', 'sam', 'charlie', 'darryl', 'gwylan', 'morgan', 'wren', 'jasper',
           'doren', 'sirris', 'cass', 'zephyr'}

def texto(s):
    return re.sub(r'<<.*?>>|<[^>]+>|\$[\w.\[\]"\']+|_\w+', ' ', s)

def palabras(s):
    return re.findall(r"[A-Za-zÁÉÍÓÚáéíóúñÑüÜ']+", texto(s))

def motivos(en, es):
    m = []
    pe, ps = palabras(en), palabras(es)
    if len(pe) >= 4:
        r = len(ps) / len(pe)
        if r > 1.9: m.append(f'agrega texto ({len(ps)} vs {len(pe)} palabras)')
        if r < 0.55: m.append(f'omite texto ({len(ps)} vs {len(pe)} palabras)')
    # nombres propios del inglés (fuera de macros) que desaparecen
    nom = {w for w in re.findall(r'\b[A-Z][a-z]{2,}\b', texto(en)) if w.lower() in NOMBRES}
    falt = [w for w in nom if w not in texto(es)]
    if falt: m.append('pierde nombre: ' + ', '.join(sorted(falt)))
    # nombres nuevos que no estaban
    nue = {w for w in re.findall(r'\b[A-Z][a-z]{2,}\b', texto(es)) if w.lower() in NOMBRES} - set(re.findall(r'\b[A-Z][a-z]{2,}\b', en))
    if nue: m.append('nombre inventado: ' + ', '.join(sorted(nue)))
    ne, ns = re.findall(r'\b\d+\b', texto(en)), re.findall(r'\b\d+\b', texto(es))
    if sorted(ne) != sorted(ns): m.append(f'números {ne} -> {ns}')
    ingl = [w for w in ps if w.lower() in ING and w.lower() not in NEUTRAS and len(w) > 2]
    if len(ingl) >= 3 or (ps and len(ingl) / len(ps) > 0.3): m.append('inglés: ' + ' '.join(ingl[:6]))
    if re.search(r'\b(vosotr\w*|vuestr\w*|\w+áis|\w+éis|os\s+\w+|foll(?!aje|eto)\w*|polla|gilipollas|coche|móvil|ordenador|zumo|chaval\w*)\b', texto(es), re.I):
        m.append('español de España')
    if es.count('"') % 2 != en.count('"') % 2: m.append('comillas')
    if re.search(r'\b(Nota|Traducción|Translation|Note)\s*:', es): m.append('comentario de Qwen')
    if '\n' in es.strip() and '\n' not in en.strip(): m.append('saltos de línea nuevos')
    return m

def main():
    todo = '--todo' in sys.argv
    n_m = int(sys.argv[sys.argv.index('--muestra') + 1]) if '--muestra' in sys.argv else 12
    lin = json.load(open(S / 'lineas_es.json', encoding='utf-8'))
    est_p = S / 'auditoria_estado.json'
    # primera vez: la base es el estado antes de la cola actual (respaldo de la revisión 2)
    base = est_p if est_p.exists() else S / 'lineas_es_rev2.json'
    previo = {} if todo else json.load(open(base, encoding='utf-8'))
    nuevas = {k: v for k, v in lin.items() if isinstance(v, str) and previo.get(k) != v}
    vet = json.load(open(S / 'vetadas.json', encoding='utf-8')) if (S / 'vetadas.json').exists() else {}
    marcadas = []
    for en, es in nuevas.items():
        if vet.get(en) == es: continue
        mm = motivos(en, es)
        if mm: marcadas.append({'en': en, 'es': es, 'motivos': mm})
    (S / 'auditoria').mkdir(exist_ok=True)
    f = S / 'auditoria' / time.strftime('%Y%m%d-%H%M.json')
    json.dump(marcadas, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump({k: v for k, v in lin.items() if isinstance(v, str)}, open(est_p, 'w', encoding='utf-8'), ensure_ascii=False)
    cola = (S / 'cola.log').read_text(encoding='utf-8').strip().splitlines()[-1:] if (S / 'cola.log').exists() else []
    print(f'líneas nuevas/cambiadas desde la revisión anterior: {len(nuevas)} | marcadas: {len(marcadas)} ({100*len(marcadas)/max(1,len(nuevas)):.1f} %) | vetadas en total: {len(vet)}')
    print('cola:', cola[0] if cola else '-')
    from collections import Counter
    print('motivos:', dict(Counter(x['motivos'][0].split(':')[0].split(' (')[0] for x in marcadas).most_common()))
    print('archivo:', f.relative_to(M))
    random.seed()
    for x in marcadas[:n_m]:
        print('\n*', ' | '.join(x['motivos'])); print('  EN:', x['en'][:300]); print('  ES:', x['es'][:300])
    # muestra al azar de las NO marcadas, para ver la calidad general
    ok = [k for k in nuevas if not any(k == x['en'] for x in marcadas)]
    for k in random.sample(ok, min(4, len(ok))):
        print('\n(al azar)'); print('  EN:', k[:300]); print('  ES:', nuevas[k][:300])

if __name__ == '__main__':
    main()

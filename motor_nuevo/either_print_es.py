"""either(...) impresos (<<print either(...)>> / <<= either(...)>>) que seguían en inglés (18/11).
Con --regenerar arma either_print_es.json desde las tablas either_print_1/2 (índices sobre ../_either.json);
siempre lo registra en finales_es.json["*"] (reemplazo exacto de la expresión)."""
import json, re, sys, importlib
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
M = Path(__file__).resolve().parent
OUT = M / 'either_print_es.json'
S = re.compile(r'(["`\'])((?:(?!\1).)*)\1')
if '--regenerar' in sys.argv:
    items = json.load(open(M.parent / '_either.json', encoding='utf-8'))
    T = {}
    for n in (1, 2): T.update(importlib.import_module(f'either_print_{n}').T)
    res, avisos = {}, 0
    for i, (e, _) in enumerate(items):
        tr = T.get(i)
        if not tr: continue
        a = e.index('either(') + 7; b = e.rindex(')')
        cad = list(S.finditer(e[a:b]))
        if len(cad) != len(tr): avisos += 1; print('aviso', i, len(cad), len(tr)); continue
        partes, pos = [], 0
        for m, t in zip(cad, tr):
            partes.append(e[a + pos:a + m.start()])
            q = m.group(1)
            partes.append(m.group(0) if t is None else q + t.replace(q, "'" if q != "'" else '"') + q)
            pos = m.end()
        nuevo = e[:a] + ''.join(partes) + e[a + pos:]
        if nuevo != e: res[e] = nuevo
    json.dump(res, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('either traducidos:', len(res), '| avisos:', avisos)
res = json.load(open(OUT, encoding='utf-8'))
F = json.load(open(M / 'finales_es.json', encoding='utf-8'))
F.setdefault('*', {}).update(res)
json.dump(F, open(M / 'finales_es.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('globales:', len(F['*']))

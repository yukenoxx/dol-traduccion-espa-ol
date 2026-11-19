"""Segunda pasada de <<= cond ? "..." : "...">> en inglés: las que llevan macros dentro de las cadenas (18/11).
Con --regenerar arma ternarios_es2.json desde ternarios_es_5.py (índices sobre ../_ternarios2.json, sacado del HTML armado);
siempre lo registra en finales_es.json["*"]. Solo cambia las cadenas que siguen a ? o :."""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
M = Path(__file__).resolve().parent
OUT = M / 'ternarios_es2.json'
S = re.compile(r'(?<=[?:])(\s*)(["`])([^"`]*)\2')
if '--regenerar' in sys.argv:
    from ternarios_es_5 import T
    items = json.load(open(M.parent / '_ternarios2.json', encoding='utf-8'))
    res, av = {}, 0
    for i, (e, _) in enumerate(items):
        tr = T.get(i)
        if not tr: continue
        n = len(S.findall(e))
        if n != len(tr): av += 1; print('aviso', i, n, len(tr)); continue
        it = iter(tr)
        def rep(m):
            t = next(it)
            return m.group(0) if t is None else m.group(1) + m.group(2) + t.replace(m.group(2), "'") + m.group(2)
        nuevo = S.sub(rep, e)
        if nuevo != e: res[e] = nuevo
    json.dump(res, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('traducidas:', len(res), 'avisos:', av)
res = json.load(open(OUT, encoding='utf-8'))
F = json.load(open(M / 'finales_es.json', encoding='utf-8'))
F.setdefault('*', {}).update(res)
json.dump(F, open(M / 'finales_es.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('globales:', len(F['*']))

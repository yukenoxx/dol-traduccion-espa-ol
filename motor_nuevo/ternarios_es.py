"""Textos de salida en inglés dentro de <<= cond ? "a" : "b">> (18/11).
Genera ternarios_es.json {expresión original: expresión traducida} a partir de las tablas ternarios_es_1..4
(índices sobre ../_ternarios.json) y lo registra en finales_es.json["*"].
Solo se cambian las cadenas que siguen a ? o : (lo que se imprime); las condiciones quedan intactas."""
import json, re, sys, importlib
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
M = Path(__file__).resolve().parent
S = re.compile(r'(?<=[?:])(\s*)(["`])([^"`]*)\2')
OUT = M / 'ternarios_es.json'
if "--regenerar" in sys.argv:   # ojo: pisa los arreglos a mano hechos sobre ternarios_es.json
    items = json.load(open(M.parent / '_ternarios.json', encoding='utf-8'))
    T = {}
    for n in range(1, 5): T.update(importlib.import_module(f'ternarios_es_{n}').T)
    res, avisos = {}, 0
    for i, (e, _) in enumerate(items):
        tr = T.get(i)
        if not tr: continue
        k = [0]
        def rep(m):
            j = k[0]; k[0] += 1
            if j >= len(tr) or tr[j] is None: return m.group(0)
            return m.group(1) + m.group(2) + tr[j].replace(m.group(2), "'") + m.group(2)
        nuevo = S.sub(rep, e)
        if k[0] != len(tr): avisos += 1; print('aviso', i, k[0], len(tr), e[:90])
        if nuevo != e: res[e] = nuevo
    # saludos: "Buen <<= ... `morning` : `afternoon`>>" -> la expresión entera
    D = '<<= Time.hour lt 12 ? "Buenos días" : "Buenas tardes">>'
    res['Buen <<= Time.hour lt 12 ? `morning` : `afternoon`>>'] = D
    res['Bien, <<= Time.hour lt 12 ? "morning" : "afternoon">>'] = D
    res['¡Bueno <<= (Time.hour lt 12 and Time.hour gt 5) ? `morning` : (Time.hour lte 17 and Time.hour gt 12) ? `afternoon` : `evening`>>!'] = \
        '¡<<= (Time.hour lt 12 and Time.hour gt 5) ? `Buenos días` : (Time.hour lte 17 and Time.hour gt 12) ? `Buenas tardes` : `Buenas noches`>>!'
    res['Buen <<= Time.hour lte 3 or Time.hour gte 18 ? "evening" : Time.hour lte 12 ? "morning" : "afternoon">>'] = \
        '<<= Time.hour lte 3 or Time.hour gte 18 ? "Buenas noches" : Time.hour lte 12 ? "Buenos días" : "Buenas tardes">>'
    json.dump(res, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('expresiones traducidas:', len(res), '| avisos:', avisos)
res = json.load(open(OUT, encoding='utf-8'))
F = json.load(open(M / 'finales_es.json', encoding='utf-8'))
# los saludos (con texto delante) primero, para que no los pise la expresión sola
F['*'] = {**{k: v for k, v in res.items() if not k.startswith('<<')}, **F.get('*', {}), **{k: v for k, v in res.items() if k.startswith('<<')}}
json.dump(F, open(M / 'finales_es.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('globales:', len(F['*']))

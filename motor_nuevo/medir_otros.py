"""Cuánto de otro juego (vanilla, New World, X-Change...) ya está cubierto por la traducción de DoLPlus.
Memoria = líneas inglés -> español sacadas de _original.html vs _motor_nuevo.html (pasajes alineados).
Uso: python medir_otros.py juego1.html [juego2.html ...]"""
import re, html, sys, json
sys.stdout.reconfigure(encoding='utf-8')
B = r'D:\traduccion degress of lewdity\extraido\JUEGO\DoLPlus'

def pasajes(f):
    t = open(f, encoding='utf-8').read()
    return {html.unescape(m.group(1)): html.unescape(m.group(2)) for m in re.finditer(r'<tw-passagedata[^>]*name="([^"]*)"[^>]*>(.*?)</tw-passagedata>', t, re.S)}

def es_texto(l):
    v = re.sub(r'<<[^>]*>>|<[^>]+>|\$[\w.]+|_\w+', ' ', l)
    return len(re.findall(r'[A-Za-z]{3,}', v)) >= 2

def palabras(l):
    return len(re.findall(r'[A-Za-z]{2,}', re.sub(r'<<[^>]*>>|<[^>]+>', ' ', l)))

O, N = pasajes(B + r'\_original.html'), pasajes(B + r'\_motor_nuevo.html')
mem = {}
for k, v in O.items():
    if k not in N: continue
    a, b = v.split('\n'), N[k].split('\n')
    if len(a) != len(b): continue
    for x, y in zip(a, b):
        x, y = x.strip(), y.strip()
        if x and x != y: mem[x] = y
textos_plus = set(l.strip() for v in O.values() for l in v.split('\n') if es_texto(l))
print('memoria:', len(mem), 'líneas traducidas; texto DoLPlus:', len(textos_plus), 'líneas')

res = {}
for f in sys.argv[1:]:
    P = pasajes(f)
    iguales = sum(1 for k, v in P.items() if O.get(k) == v)
    nuevos = [k for k in P if k not in O]
    tot = cub = pt = pc = 0; falt = {}
    for k, v in P.items():
        for l in v.split('\n'):
            s = l.strip()
            if not es_texto(s): continue
            w = palabras(s); tot += 1; pt += w
            if s in mem or (s in textos_plus and s not in mem and O.get(k) == v):
                cub += 1; pc += w
            else:
                falt[k] = falt.get(k, 0) + w
    top = sorted(falt.items(), key=lambda x: -x[1])[:8]
    r = dict(pasajes=len(P), iguales_a_plus=iguales, pasajes_nuevos=len(nuevos), lineas_texto=tot,
             lineas_cubiertas=round(100 * cub / tot, 1), palabras=pt, palabras_faltan=pt - pc,
             palabras_cubiertas=round(100 * pc / pt, 1), mas_faltantes=top)
    res[f] = r
    print('\n==', f.split('\\')[-1].split('/')[-1]); [print(f'  {a}: {b}') for a, b in r.items()]
json.dump(res, open(r'D:\traduccion degress of lewdity\motor_nuevo\salida\medicion_otros.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

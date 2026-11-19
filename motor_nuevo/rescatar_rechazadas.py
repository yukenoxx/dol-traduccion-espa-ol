"""Rescata rechazadas de Qwen que solo fallaron por los bordes de la línea (la coma o comilla final de una lista de
textos: "Bien, pero espero que colabores." en vez de "Bien, pero espero que colabores.",). Copia los bordes del inglés
y vuelve a pasar TODAS las comprobaciones de corregir_lineas (y la de macros perdidas); solo acepta las que pasan.
Uso: python rescatar_rechazadas.py salida/ultima_tanda.json.rechazadas [--aplicar]"""
import json, sys, re, collections
sys.stdout.reconfigure(encoding='utf-8')
import corregir_lineas as C
INGLES = re.compile(r"\b(?:the|you|your|with|and|his|her|pussy|cock|dick|ass|while|into|from|that|this|it's|don't|I'm)\b", re.I)
BORDE =r"""[\s"'`,;:()\[\]{}\\]*"""

def macros_perdidas(antes, nuevo):
    ca = collections.Counter(m.lower() for m in re.findall(r'<<[^>]*>>', antes))
    cn = collections.Counter(m.lower() for m in re.findall(r'<<[^>]*>>', nuevo))
    return bool(ca - cn)

def pasa(en, es_antes, q):
    return (C.firma(q) == C.firma(en) and C.esqueleto_ok(en, q) and C.lo_ok(en, q) and C.codigo_igual(en, q)
            and C.literales_ok(en, q) and C.marcas_ok(en, q) and C.logica_igual(en, q) and not C.POSES.search(q)
            and len(q) > 0.4 * len(es_antes) and not macros_perdidas(es_antes, q))

def reparar(en, q):
    ini_en = re.match(BORDE, en).group(); fin_en = re.search(BORDE + '$', en).group()
    cuerpo = q[len(re.match(BORDE, q).group()):]
    fq = re.search(BORDE + '$', cuerpo).group()
    if fq: cuerpo = cuerpo[:-len(fq)]
    # el punto/signo final dentro de la comilla se conserva si el inglés también lo tiene
    return ini_en + cuerpo + fin_en

def main():
    f = sys.argv[1]; aplicar = '--aplicar' in sys.argv
    lin = json.load(open('salida/lineas_es.json', encoding='utf-8'))
    ok = {}; n = 0
    for l in open(f, encoding='utf-8'):
        x = json.loads(l); n += 1
        en, q = x['en'], C.latam(re.sub(r'[«»]', '"', x['qwen']))
        antes = lin.get(en, x['es'])
        # solo textos de listas/objetos entre comillas (el caso de los bordes); comentarios y código se quedan rechazados
        if not re.match(r'\s*(?:text:\s*|hint:\s*)?["\'`]', en): continue
        r = reparar(en, q)
        if not pasa(en, antes, r): continue
        vis = re.sub(r'<<[^>]*>>|<[^>]+>|\$\{[^}]*\}|\$[\w.\[\]]+', ' ', r)
        if INGLES.search(vis): continue                      # dejó palabras en inglés
        if re.search(r'\bcog\w*', r, re.I) and not re.search(r'fuck', en, re.I): continue   # coger = sexo en latino
        if re.search(r'\b(?:baja|sube|mueve|lleva)\s+<<him|\bde\s+<<(?:his|him|her)\b', r): continue    # calco con macro inglesa
        # comillas: mismas escapadas y sin escapar que el inglés (si no, se rompe la cadena de JavaScript)
        if any(en.count(c) != r.count(c) for c in ('\\"', "\\'", '`')): continue
        if en.replace('\\"', '').count('"') != r.replace('\\"', '').count('"'): continue
        if re.search(r'\bvos(?:otros|otras)\b|\bvuestr', r, re.I): continue      # español de España
        if len(re.findall(r'<<nnpc_', en)) != len(re.findall(r'<<nnpc_', r)): continue
        ok[en] = r
    print(f'rechazadas {n} | rescatadas {len(ok)}')
    for en, es in list(ok.items())[:None if '--ver' in sys.argv else 12]: print('  EN:', en[:100]); print('  ES:', es[:100])
    if aplicar:
        lin.update(ok)
        json.dump(lin, open('salida/lineas_es.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
        print('aplicadas')

if __name__ == '__main__': main()

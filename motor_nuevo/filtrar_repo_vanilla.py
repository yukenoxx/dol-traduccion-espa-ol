"""Deja en el repositorio solo traducciones de texto que existe en el DoL vanilla 0.5.13.8 (nada exclusivo de DoLPlus):
líneas de Qwen, versiones previas, vetadas y diccionario. Clave se queda si es una línea del vanilla, un trozo de texto
entre sintaxis de una línea del vanilla, o una cadena entre comillas del vanilla.
Uso: python filtrar_repo_vanilla.py   (después de preparar_repo.py)"""
import json, re, html, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
import reensamblar as RE
M = Path(__file__).resolve().parent; REPO = M.parent / 'repo_github'
t = (M.parent / 'Degrees of Lewdity' / 'Degrees of Lewdity 0.5.13.8.html').read_text(encoding='utf-8')
u = html.unescape(t)
claves = set()
for l in u.split('\n'):
    s = l.strip()
    if not s: continue
    claves.add(s)
    for p in RE.SINTAXIS.split(s):
        p2 = p.strip()
        if p2: claves.add(p2); claves.add(p)
for src in (t, u):   # u: dentro de los pasajes las comillas van escapadas (&quot;), hay que buscarlas sin escapar
    for m in re.finditer(r'"((?:\\.|[^"\\\n])*)"|\'((?:\\.|[^\'\\\n])*)\'|`([^`]*)`', src):
        x = m.group(1) or m.group(2) or m.group(3)
        if not x: continue
        claves.add(x); claves.add(x.strip())
        claves.add(x.replace("\\'", "'")); claves.add(x.replace('\\"', '"'))
        for p in RE.SINTAXIS.split(x):
            if p.strip(): claves.add(p); claves.add(p.strip())
# textos de enlace [[texto|destino]] / [[texto]] / [[texto->destino]] (el armado los busca en lineas_es.json)
for m in re.finditer(r'\[\[([^\]|]+?)(?:\||->|\]\])', u):
    claves.add(m.group(1)); claves.add(m.group(1).strip())
# claves que el armado del vanilla consultó de verdad (registrar_claves_usadas.py): formas intermedias como "su hand"
_us = M / 'salida' / 'claves_usadas.json'
if _us.exists(): claves.update(json.load(open(_us, encoding='utf-8')))
print('claves del vanilla:', len(claves))
def filtrar(p):
    if not p.exists(): return
    d = json.load(open(p, encoding='utf-8'))
    # también se queda si el texto aparece tal cual en el vanilla (trozos de línea que el armado usa)
    n0 = len(d); d = {k: v for k, v in d.items() if k in claves or k.strip() in claves or (k.strip() and (k.strip() in u or k.strip() in t))}
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False)
    print(f'{p.name}: {n0} -> {len(d)}')
S = REPO / 'motor_nuevo' / 'salida'
for f in ['lineas_es.json', 'lineas_es_rev2.json', 'lineas_es_audit1.json', 'lineas_es_qwen1.json', 'vetadas.json']: filtrar(S / f)
filtrar(REPO / 'datos' / 'diccionario.json')
for f in ['lineas_manual.json', 'pasaje_literales.json']:
    pass   # archivos a mano: pequeños, se dejan completos (lo de DoLPlus no se aplica en el vanilla)

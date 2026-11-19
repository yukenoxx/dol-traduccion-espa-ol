"""Revisa con Node el código JavaScript que vive DENTRO de los pasajes: bloques <<script>> y <<twinescript>>.
Los <<twinescript>> usan la sintaxis de SugarCube ($var, _var, is, gt, and...): se pasan a JavaScript con la misma
idea de Scripting.desugar antes de revisarlos. Solo se revisan los bloques que difieren del original; un bloque
se marca como roto únicamente si el del original compila y el traducido no.
Uso: python node_pasajes.py <original.html> <armado.html>   (código de salida 1 si hay bloques rotos)"""
import re, html, sys, subprocess, tempfile, shutil
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
NODE = shutil.which('node') or r'C:\Program Files\nodejs\node.exe'
RS = re.compile(r'<<(twine)?script>>(.*?)<</(?:twine)?script>>', re.S)
OPS = {'is': '===', 'isnot': '!==', 'eq': '==', 'neq': '!=', 'gt': '>', 'gte': '>=', 'lt': '<', 'lte': '<=',
       'and': '&&', 'or': '||', 'not': '!', 'def': '"undefined" !== typeof', 'ndef': '"undefined" === typeof', 'to': '='}

def _plantilla(s):
    """`...${expr}...`: desugar de cada expr, con llaves anidadas ({a: 1}) bien contadas."""
    out, i = [], 0
    while True:
        j = s.find('${', i)
        if j < 0: out.append(s[i:]); return ''.join(out)
        out.append(s[i:j + 2]); k, prof, q = j + 2, 1, None
        while k < len(s) and prof:
            c = s[k]
            if q:
                if c == '\\': k += 1
                elif c == q: q = None
            elif c in '"\'': q = c
            elif c == '{': prof += 1
            elif c == '}': prof -= 1
            k += 1
        out.append(desugar(s[j + 2:k - 1]) + '}'); i = k

def desugar(js):
    """$x -> State.variables.x, _x -> State.temporary.x, is/gt/and... -> operadores, fuera de cadenas y comentarios."""
    out, i, n = [], 0, len(js)
    tok = re.compile(r'''(?P<str>"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|`(?:\\.|[^`\\])*`)|(?P<com>//[^\n]*|/\*.*?\*/)|(?P<var>\$(?=[A-Za-z_])|(?<![\w.$])_(?=[A-Za-z_]))|(?P<op>\b(?:isnot|is|eq|neq|gte|gt|lte|lt|and|or|not|ndef|def|to)\b)''', re.S)
    for m in tok.finditer(js):
        out.append(js[i:m.start()]); i = m.end()
        if m.group('str') and m.group(0).startswith('`'):
            # dentro de `...${expr}...` la expresión también es SugarCube
            out.append(_plantilla(m.group(0)))
        elif m.group('str') or m.group('com'): out.append(m.group(0))
        elif m.group('var'): out.append('State.variables.' if m.group(0) == '$' else 'State.temporary.')
        else: out.append(OPS[m.group(0)])
    out.append(js[i:])
    return ''.join(out)

def bloques(f):
    t = open(f, encoding='utf-8').read()
    res = {}
    for m in re.finditer(r'<tw-passagedata[^>]*name="([^"]*)"[^>]*>(.*?)</tw-passagedata>', t, re.S):
        nom = html.unescape(m.group(1))
        for k, b in enumerate(RS.finditer(html.unescape(m.group(2)))):
            res[(nom, k)] = (bool(b.group(1)), b.group(2))
    return res

def compila(lista):
    """lista de (twine, código) -> lista de bool (compila o no), revisando todo junto y, si falla, uno por uno."""
    def archivo(items):
        return '\n'.join(f'function __b{i}() {{\n{desugar(c) if tw else c}\n}}' for i, (tw, c) in enumerate(items))
    def ok(txt):
        with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False, encoding='utf-8') as tf: tf.write(txt)
        r = subprocess.run([NODE, '--check', tf.name], capture_output=True, text=True, encoding='utf-8', errors='replace')
        Path(tf.name).unlink(missing_ok=True)
        return r.returncode == 0, r.stderr
    if not lista: return []
    if ok(archivo(lista))[0]: return [True] * len(lista)
    return [ok(archivo([x]))[0] for x in lista]

def revisar(f_o, f_n):
    if not Path(NODE).exists(): print('node_pasajes: Node no está instalado, se omite'); return 0
    bo, bn = bloques(f_o), bloques(f_n)
    distintos = [k for k in bn if k in bo and bn[k] != bo[k]] + [k for k in bn if k not in bo]
    if not distintos:
        print(f'código de pasajes (node): {len(bn)} bloques, ninguno cambió'); return 0
    nuevos = compila([bn[k] for k in distintos])
    orig = compila([bo[k] for k in distintos if k in bo])
    rotos, j = [], 0
    for k, okn in zip(distintos, nuevos):
        oko = True
        if k in bo: oko = orig[j]; j += 1
        if oko and not okn: rotos.append(k)
    print(f'código de pasajes (node): {len(bn)} bloques, {len(distintos)} cambiados, ROTOS: {len(rotos)}')
    for k in rotos[:10]: print('   ¡roto!', k[0], 'bloque', k[1])
    return 1 if rotos else 0

MAC = re.compile(r'<<(set|if|elseif|run|print|=|-|unset)\s+((?:[^<>"\'`]|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|`(?:\\.|[^`\\])*`|<(?!<)|>(?!>))*)>>')

def expresiones(f):
    t = html.unescape(open(f, encoding='utf-8').read())
    s = set()
    for m in re.finditer(r'<tw-passagedata[^>]*>(.*?)</tw-passagedata>', t, re.S):
        for x in MAC.finditer(m.group(1)):
            if '<<' in x.group(2): continue
            s.add((x.group(1), x.group(2).strip()))
    return s

def revisar_macros(f_o, f_n):
    """Expresiones de <<set>>/<<if>>/<<print>>... que no existen en el original (traducidas): deben compilar."""
    eo, en = expresiones(f_o), expresiones(f_n)
    nuevas = sorted(en - eo)
    def js(tipo, e):
        if tipo == 'unset': return ''
        return '(' + desugar(e) + ');' if tipo != 'set' else desugar(e) + ';'
    lista = [(False, js(t, e)) for t, e in nuevas]
    res = compila(lista)
    # comparación justa: las que tampoco compilan en el original con el mismo armado (sintaxis de SugarCube que Node no entiende)
    malas = [n for n, ok in zip(nuevas, res) if not ok]
    print(f'macros (node): {len(en)} expresiones, {len(nuevas)} distintas del original, no compilan: {len(malas)}')
    for t, e in malas[:10]: print(f'   ¡revisar! <<{t} {e[:110]}>>')
    return malas

if __name__ == '__main__':
    r1 = revisar(sys.argv[1], sys.argv[2])
    r2 = revisar_macros(sys.argv[1], sys.argv[2])
    sys.exit(1 if r1 or r2 else 0)

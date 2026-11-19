"""Motor nuevo — acciones de combate/sexo.
El juego arma las opciones como claves de objetos: <<set _leftaction["Pull your "+$worn.under_lower.name+" to the side"] to "...">>
y en literales {"Rest": "rest", ...}. La clave se muestra en pantalla; el valor es interno (no se toca).
Este script extrae cada clave como PLANTILLA: los trozos de texto quedan fijos y cada expresión se vuelve {0}, {1}...
Salida: salida/acciones.json [{"en": "Pull your {0} to the side", "exprs": ["$worn.under_lower.name"], "n": veces}]"""
import re, html, json, collections
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent
OUT = RAIZ / 'motor_nuevo' / 'salida'

def partes(expr):
    """Parte una concatenación JS/SugarCube de nivel superior en [('s', texto) | ('e', expresión)]."""
    out, i, n, buf, prof = [], 0, len(expr), '', 0
    while i < n:
        ch = expr[i]
        if ch in '"\'`' and prof == 0 and not buf.strip():
            j = i + 1
            while j < n and expr[j] != ch:
                j += 2 if expr[j] == '\\' else 1
            out.append(('s', expr[i + 1:j].replace('\\' + ch, ch))); i = j + 1; buf = ''
            continue
        if ch in '([{': prof += 1
        elif ch in ')]}': prof -= 1
        if ch == '+' and prof == 0:
            if buf.strip(): out.append(('e', buf.strip()))
            buf = ''
        else:
            buf += ch
        i += 1
    if buf.strip(): out.append(('e', buf.strip()))
    return out

def clave_cierre(s, i):
    """Índice del ']' que cierra el '[' en s[i]."""
    prof, q, j = 0, None, i
    while j < len(s):
        ch = s[j]
        if q:
            if ch == '\\': j += 1
            elif ch == q: q = None
        elif ch in '"\'`': q = ch
        elif ch == '[': prof += 1
        elif ch == ']':
            prof -= 1
            if prof == 0: return j
        j += 1
    return -1

def main():
    s = html.unescape((RAIZ / 'extraido' / 'Proyecto' / 'work' / 'original.html').read_text(encoding='utf-8'))
    cont = collections.Counter(); exprs = {}
    for m in re.finditer(r'<<set\s+_\w*(?:action|Hand|actions|_feet|_mouth|_penis|_vagina|_anus)\w*\[', s):
        a = m.end() - 1; b = clave_cierre(s, a)
        if b < 0 or not re.match(r'\s*to\b', s[b + 1:b + 10]): continue
        ps = partes(s[a + 1:b])
        if not any(t == 's' and re.search(r'[A-Za-z]{2}', x) for t, x in ps): continue
        k = 0; tpl = ''; ex = []
        for t, x in ps:
            if t == 's': tpl += x
            else: tpl += '{%d}' % k; ex.append(x); k += 1
        cont[tpl] += 1; exprs.setdefault(tpl, ex)
    # literales {"Rest": "rest", ...} de sexDefaults/tentacleDefaults
    for m in re.finditer(r'<<set\s+_\w+ to \{(.*?)\}>>', s, re.S):
        for k in re.findall(r'"([^"]+)"\s*:\s*"[^"]*"', m.group(1)):
            if re.search(r'[A-Za-z]{2}', k) and ' ' in k or k[:1].isupper():
                cont[k] += 1; exprs.setdefault(k, [])
    res = [{'en': t, 'exprs': exprs[t], 'n': n} for t, n in cont.most_common()]
    json.dump(res, open(OUT / 'acciones.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('plantillas', len(res), '| con huecos', sum(1 for r in res if r['exprs']))
    ex = collections.Counter(e for r in res for e in r['exprs'])
    print(ex.most_common(25))

if __name__ == '__main__':
    main()

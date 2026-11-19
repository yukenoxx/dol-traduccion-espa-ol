"""Motor nuevo — paso 3 (preparación): líneas que Qwen debe corregir.
Toma cada línea del código original que tiene texto narrativo con una macro "de texto" en medio (pronombres,
personas, cuerpo...) y arma {pasaje, en, es}: es = borrador rearmado con el diccionario (mismas macros).
Salida: salida/lineas_qwen.json"""
import re, html, json, collections
from pathlib import Path
import reensamblar as RE
RAIZ = Path(r'D:\traduccion degress of lewdity')
OUT = RAIZ / 'motor_nuevo' / 'salida'
# macros de control: si aparecen en la línea, la línea se trata aparte (bloques)
CONTROL = re.compile(r'<<(?:/?if|else|elseif|/?switch|case|default|/?for|break|continue|/?link|/?button|/?linkreplace|/?linkappend|/?capture|/?silently|/?nobr|/?widget|/?script|/?replace|/?append|/?prepend|/?timed|/?repeat|/?addclass|/?removeclass|goto|include|/?do|/?redo|set|unset|run|/?actions\w*)\b')
TEXTO = re.compile(r'<<([A-Za-z_]\w*)\b[^<>]*>>')

def bloques():
    """Líneas con macros de control (<<if>>/<<else>>/<<switch>>...) y texto: la oración puede venir partida en ramas.
    Se manda la línea entera; la validación exige las mismas macros de control en el mismo orden."""
    d = RE.diccionario()
    s = RE.ORIG.read_text(encoding='utf-8')
    pas = re.findall(r'<tw-passagedata pid="\d+" name="([^"]*)" tags="([^"]*)"[^>]*>(.*?)</tw-passagedata>', s, re.S)
    items, vistos = [], set()
    for name, tags, body in pas:
        for line in html.unescape(body).split('\n'):
            if not CONTROL.search(line): continue
            txt = re.sub(r'<<.*?>>|<[^>]+>|/\*.*?\*/|<!--.*?-->', ' ', line)
            if len(re.findall(r'[A-Za-z]{2,}', txt)) < 3: continue
            l = line.strip()
            if l in vistos: continue
            vistos.add(l)
            est = {'pal': 0, 'ok': 0, 'falta': 0, 'faltan': collections.Counter(), 'mac_ok': 0, 'mac_falta': 0}
            items.append({'p': html.unescape(name), 'en': l, 'es': RE.pasaje_es(l, d, est), 'falta': est['falta']})
    json.dump(items, open(OUT / 'lineas_bloques.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('líneas con bloques distintas', len(items), '| palabras', sum(len(re.findall(r'[A-Za-z]+', x['en'])) for x in items))

def main():
    import sys
    if '--bloques' in sys.argv: return bloques()
    d = RE.diccionario()
    s = RE.ORIG.read_text(encoding='utf-8')
    pas = re.findall(r'<tw-passagedata pid="\d+" name="([^"]*)" tags="([^"]*)"[^>]*>(.*?)</tw-passagedata>', s, re.S)
    items, simples, conbloque = [], 0, 0
    vistos = set()
    for name, tags, body in pas:
        if 'widget' in tags.split(): pass
        for line in html.unescape(body).split('\n'):
            txt = re.sub(r'<<.*?>>|<[^>]+>', ' ', line)
            if len(re.findall(r'[A-Za-z]{2,}', txt)) < 2: continue
            inl = [m for m in TEXTO.finditer(line)
                   if re.search(r'[A-Za-z]{2}', re.sub(r'<<.*?>>|<[^>]+>', '', line[:m.start()])) and re.search(r'[A-Za-z]{2}', re.sub(r'<<.*?>>|<[^>]+>', '', line[m.end():]))]
            if not inl: continue
            if CONTROL.search(line): conbloque += 1; continue
            simples += 1
            l = line.strip()
            if l in vistos: continue
            vistos.add(l)
            est = {'pal': 0, 'ok': 0, 'falta': 0, 'faltan': collections.Counter(), 'mac_ok': 0, 'mac_falta': 0}
            es = RE.pasaje_es(l, d, est)
            items.append({'p': html.unescape(name), 'en': l, 'es': es, 'falta': est['falta']})
    json.dump(items, open(OUT / 'lineas_qwen.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('líneas simples', simples, 'distintas', len(items), '| con bloques (aparte)', conbloque)
    print('palabras en inglés', sum(len(re.findall(r'[A-Za-z]+', x['en'])) for x in items))

if __name__ == '__main__':
    main()

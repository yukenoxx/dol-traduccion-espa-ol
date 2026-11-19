"""Descripciones de ropa/objetos del JavaScript del juego (description: "...") sin traducción en el diccionario
-> salida/descripciones.json para Qwen (etapa 5). armar_nuevo.py las aplica solo a los valores description: "...".
Uso: python hacer_descripciones.py"""
import re, html, sys, json
from pathlib import Path
import reensamblar as RE
sys.stdout.reconfigure(encoding='utf-8')
M = Path(__file__).parent

def leer():
    o = html.unescape(open(M.parent / 'extraido' / 'JUEGO' / 'DoLPlus' / '_original.html', encoding='utf-8').read())
    return sorted(set(x.replace("\\'", "'") for x in re.findall(r'\bdescription:\s*"((?:[^"\\]|\\.)*)"', o)))

def main():
    d = RE.diccionario()
    items = [{'p': 'descripciones', 'en': x, 'es': d.get(x, x), 'falta': 0} for x in leer()
             if x not in d and re.search(r'[A-Za-z]{3}', x) and '\\' not in x]
    json.dump(items, open(M / 'salida' / 'descripciones.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('descripciones para Qwen:', len(items), '| palabras:', sum(len(x['en'].split()) for x in items))

if __name__ == '__main__':
    main()

"""Textos de enlaces [[texto|destino]] que siguen en inglés (con macros: "Let <<him>> go") -> salida/enlaces.json para Qwen.
armar_nuevo.py traduce solo el texto del enlace (nunca el destino). Uso: python hacer_enlaces.py"""
import re, html, json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
M = Path(__file__).parent
ING = set(json.load(open(M.parent / 'extraido' / 'JUEGO' / 'DoLPlus' / '_pruebas' / 'ingles.json', encoding='utf-8')))

def ingles(t):
    w = re.findall(r"[A-Za-z']{2,}", re.sub(r'<<.*?>>', ' ', t))
    return len(w) >= 1 and sum(x.lower() in ING for x in w) / len(w) >= 0.6 and not re.search(r'[áéíóúñ¿¡]', t)

def main():
    n = html.unescape(open(M.parent / 'extraido' / 'JUEGO' / 'DoLPlus' / '_motor_nuevo.html', encoding='utf-8').read())
    vistos, items = set(), []
    for t, d in re.findall(r'\[\[([^\]|]+)\|([^\]]+)\]\]', n):
        t2 = t.strip()
        if t2 in vistos or not ingles(t2) or t2[:1] in '"`\'' or '$' in re.sub(r'<<.*?>>', '', t2) and '<<' not in t2: continue
        vistos.add(t2)
        items.append({'p': 'enlace', 'en': t2, 'es': t2, 'falta': 0})
    json.dump(items, open(M / 'salida' / 'enlaces.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('textos de enlace para Qwen:', len(items))

if __name__ == '__main__':
    main()

"""Etapa 6: líneas que Qwen devolvió iguales al inglés (sobre todo diálogos dentro de `...` en listas) -> se reintentan
con el prompt actual. Salida: salida/reintento_ingles.json (para corregir_lineas.py --rehacer)."""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
from solo_codigo import visible, solo_codigo, es_js
M = Path(__file__).parent; S = M / 'salida'
ING = set(json.load(open(M.parent / 'extraido' / 'JUEGO' / 'DoLPlus' / '_pruebas' / 'ingles.json', encoding='utf-8')))

def ingles(t):
    t = re.sub(r'<<.*?>>', ' ', t)
    w = re.findall(r"[A-Za-z']{2,}", t)
    return len(w) >= 3 and sum(x.lower() in ING for x in w) / len(w) >= 0.6 and not re.search(r'[áéíóúñ¿¡]', t)

def main():
    lin = json.load(open(S / 'lineas_es.json', encoding='utf-8'))
    items = [{'en': en, 'es': es} for en, es in lin.items()
             if isinstance(es, str) and ingles(es) and not solo_codigo(en) and not es_js(en) and not re.search(r'-->\s*$|^\s*(/\*|<!--|-\s*<<)', en)]
    json.dump(items, open(S / 'reintento_ingles.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('líneas que siguen en inglés para reintentar:', len(items))

if __name__ == '__main__':
    main()

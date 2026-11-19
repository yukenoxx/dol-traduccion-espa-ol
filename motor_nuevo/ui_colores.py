"""Nombres de colores de tintes, maquillaje y condones que el juego muestra sueltos (tienda de cosméticos, espejo, peluquería):
se agregan a pantalla_manual.json (nodos de texto exactos, en minúscula y con mayúscula inicial). Las claves internas siguen en inglés."""
import json, sys
sys.stdout.reconfigure(encoding='utf-8')
from pathlib import Path
M = Path(__file__).resolve().parent
C = {
    'red': 'rojo', 'ebony': 'ébano', 'jet black': 'negro azabache', 'black': 'negro', 'blond': 'rubio', 'soft blond': 'rubio suave',
    'platinum blond': 'rubio platino', 'golden': 'dorado', 'ashy blond': 'rubio cenizo', 'strawberry blond': 'rubio fresa',
    'dark brown': 'castaño oscuro', 'brown': 'castaño', 'copper brown': 'castaño cobrizo', 'soft brown': 'castaño suave',
    'light brown': 'castaño claro', 'burnt orange': 'naranja quemado', 'ginger': 'pelirrojo', 'blood orange': 'naranja sangre',
    'blue': 'azul', 'deep blue': 'azul profundo', 'neon blue': 'azul neón', 'frost blue': 'azul escarcha', 'green': 'verde',
    'dark lime': 'lima oscuro', 'toxic green': 'verde tóxico', 'teal': 'verde azulado', 'aquamarine': 'aguamarina', 'pink': 'rosa',
    'bright pink': 'rosa brillante', 'hot pink': 'rosa intenso', 'soft pink': 'rosa suave', 'rose gold': 'oro rosa', 'crimson': 'carmesí',
    'wine': 'vino', 'purple': 'morado', 'medium purple': 'morado medio', 'bright purple': 'morado brillante', 'grey': 'gris', 'white': 'blanco',
    'snow white': 'blanco nieve', 'rosy pink': 'rosa rosado', 'light pink': 'rosa claro', 'light green': 'verde claro', 'lime': 'lima',
    'light blue': 'azul claro', 'orange': 'naranja', 'yellow': 'amarillo', 'dark red': 'rojo oscuro', 'silver': 'plateado', 'plain': 'liso',
}
P = {}
for en, es in C.items():
    P[en] = es; P[en[0].upper() + en[1:]] = es[0].upper() + es[1:]
for en in ['black', 'brown', 'light brown', 'red', 'orange', 'yellow', 'green', 'blue', 'pink', 'purple', 'white']:
    es = C[en] if en not in ('brown', 'light brown') else {'brown': 'café', 'light brown': 'café claro'}[en]
    P[en + ' (waterproof)'] = es + ' (a prueba de agua)'
    P[en[0].upper() + en[1:] + ' (waterproof)'] = es[0].upper() + es[1:] + ' (a prueba de agua)'
P['Lught brown (waterproof)'] = 'Café claro (a prueba de agua)'   # errata del original
p = M / 'pantalla_manual.json'; d = json.load(open(p, encoding='utf-8'))
n = sum(1 for k, v in P.items() if d.get(k) != v)
for k, v in P.items(): d.setdefault(k, v) if k in d and d[k] and not d[k] == k else d.__setitem__(k, v)
json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('colores agregados/actualizados:', n)

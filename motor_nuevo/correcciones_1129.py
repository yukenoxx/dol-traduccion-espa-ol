"""Correcciones 29/11: armario sin selector de partes (Qwen cambió "is" por "es" dentro de @class) y textos del armario."""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
M = Path(__file__).resolve().parent
G = {
 '($lastWardrobeSlot es _wardrobeLink.id': '($lastWardrobeSlot is _wardrobeLink.id',
 '($chosenFurnitureCategory es _furniLink.id': '($chosenFurnitureCategory is _furniLink.id',
 "label: 'Over Head'": "label: 'Sobre la cabeza'", "label: 'Over Upper'": "label: 'Sobre el torso'", "label: 'Over Lower'": "label: 'Sobre la cintura'",
 "label: 'Head' }": "label: 'Cabeza' }", "label: 'Face' }": "label: 'Cara' }", "label: 'Neck' }": "label: 'Cuello' }",
 "label: 'Upper' }": "label: 'Torso' }", "label: 'Lower' }": "label: 'Parte de abajo' }",
 "label: 'Under Upper' }": "label: 'Ropa interior de arriba' }", "label: 'Under Lower' }": "label: 'Ropa interior de abajo' }",
 "label: 'Hands' }": "label: 'Manos' }", "label: 'Handheld' }": "label: 'En la mano' }", "label: 'Legs' }": "label: 'Piernas' }", "label: 'Feet' }": "label: 'Pies' }",
 'Reparación (0,05 por pieza)': 'Reparar (0:05 por pieza)',
 '<<link "Use ropa al azar">>': '<<link "Ponerte ropa al azar">>',
 '<<wearlink_norefresh "Strip" ': '<<wearlink_norefresh "Quitártela" ',
 '<<wearlink_norefresh "Large towel" ': '<<wearlink_norefresh "Toalla grande" ',
 '\t__Clothing sets__\n': '\t__Conjuntos de ropa__\n',
 '\t__Clothing__\n': '\t__Ropa__\n',
}
F = json.load(open(M / 'finales_es.json', encoding='utf-8'))
F.setdefault('*', {}).update(G)
json.dump(F, open(M / 'finales_es.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('globales:', len(F['*']))
# (añadido luego a mano en finales "*": título de la lista del armario con nombre de la parte en español)

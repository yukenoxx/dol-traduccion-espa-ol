"""Líneas ya traducidas cuyo <<lo>> no sale de un <<him>> del inglés (Qwen lo usó como "su" o como sujeto):
se mandan de nuevo a Qwen con la regla en el prompt. Salida: salida/reintento_lo.json"""
import json
from pathlib import Path
import corregir_lineas as CL
S = Path(__file__).parent / 'salida'
es = json.load(open(S / 'lineas_es.json', encoding='utf-8'))
mal = [{'en': k, 'es': v} for k, v in es.items() if not CL.lo_ok(k, v)]
json.dump(mal, open(S / 'reintento_lo.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('reintento <<lo>>:', len(mal))

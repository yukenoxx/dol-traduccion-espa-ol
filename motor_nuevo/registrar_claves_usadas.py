"""Arma el vanilla registrando qué claves de lineas/diccionario consulta el armado (para filtrar el repositorio sin perder nada).
Uso: python registrar_claves_usadas.py <original.html> <salida.html>  -> salida/claves_usadas.json"""
import json, sys
from pathlib import Path
M = Path(__file__).resolve().parent
USADAS = set()
class D(dict):
    def get(self, k, *a):
        USADAS.add(k) if isinstance(k, str) else None; return dict.get(self, k, *a)
    def __getitem__(self, k):
        USADAS.add(k) if isinstance(k, str) else None; return dict.__getitem__(self, k)
    def __contains__(self, k):
        USADAS.add(k) if isinstance(k, str) else None; return dict.__contains__(self, k)
_load = json.load
OBJ = ('lineas_es', 'vetadas', 'diccionario')
def load(f, *a, **kw):
    r = _load(f, *a, **kw)
    if isinstance(r, dict) and any(o in str(getattr(f, 'name', '')) for o in OBJ): return D(r)
    return r
json.load = load
import reensamblar as RE
_dic = RE.diccionario
RE.diccionario = lambda: D(_dic())
sys.argv = [sys.argv[0]] + sys.argv[1:]
import armar_nuevo as A
try:
    A.main()
finally:
    json.dump(sorted(USADAS), open(M / 'salida' / 'claves_usadas.json', 'w', encoding='utf-8'), ensure_ascii=False)
    print('claves usadas:', len(USADAS))

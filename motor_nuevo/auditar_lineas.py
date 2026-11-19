"""Motor nuevo — paso 3b: auditoría de salida/lineas_es.json tras la pasada de Qwen.
1) Arreglo determinista: artículo fijo delante de una macro de persona ("el <<person>>" -> "<<el>> <<person>>").
2) Detecta líneas sospechosas (adjetivo de 3.ª persona sin <<o>> cuando la línea habla de un NPC) y las
   lista en salida/sospechosas.json para reenviarlas a Qwen.
Uso: python auditar_lineas.py [--aplicar]"""
import re, json, sys, collections
from pathlib import Path
OUT = Path(r'D:\traduccion degress of lewdity\motor_nuevo\salida')
FAM = r'(b|child|nnpc_|farm_|steed_|pinch|orphanHawk)?'
PERS = r'<<(person\d?|personsimple)>>'
ART = {'el': 'el', 'la': 'el', 'El': 'El', 'La': 'El', 'un': 'un', 'una': 'un', 'Un': 'Un', 'Una': 'Un',
       'del': 'del', 'Del': 'Del', 'al': 'al', 'Al': 'Al'}
# "de la" / "a la" delante de persona
def articulos(es):
    n = 0
    def r(m):
        nonlocal n; n += 1
        return '<<' + ART[m.group(1)] + '>> ' + m.group(2)
    # <<personN>> solo fija el NPC (no imprime): el artículo va después de él
    es = re.sub(r'\b(el|la|El|La|un|una|Un|Una|del|Del|al|Al|de la|De la|a la|A la) (<<person\d>>)', lambda m: m.group(2) + m.group(1) + ' ', es)
    es = re.sub(r'\b(el|la|El|La|un|una|Un|Una|del|Del|al|Al) (<<(?:person|personsimple)>>)', r, es)
    def r2(m):
        nonlocal n; n += 1
        return ('<<Del>> ' if m.group(1) == 'De' else '<<del>> ' if m.group(1) == 'de' else '<<al>> ' if m.group(1) == 'a' else '<<Al>> ') + m.group(2)
    es = re.sub(r'\b(de|De|a|A) la (<<(?:person|personsimple)>>)', r2, es)
    return es, n

NPC = re.compile(r'<<' + FAM + r'(he|He|him|Him|his|His|himself|hes|Hes)\b|' + PERS)
VERBO = r'(?:está|estaba|parece|parecía|se ve|se veía|se pone|se puso|se siente|se sentía|luce|queda|se queda|se quedó|es|era|sigue|se muestra)'
ADJ = re.compile(r'\b' + VERBO + r'\s+(?:muy |tan |un poco |algo |más |bastante |completamente |totalmente )?([a-záéíóúñ]+(?:ad|id|os|iv|ient|ont|uert|iert|ech)[oa]s?|[a-záéíóúñ]{3,}[oa])\b')
NO_ADJ = {'nada', 'toda', 'todo', 'otra', 'otro', 'cosa', 'nadie', 'algo', 'como', 'para', 'esta', 'esto', 'ella', 'mucho', 'mucha', 'poco', 'poca', 'casa', 'hora', 'ahora', 'cuenta', 'pronto', 'claro', 'cierto', 'mismo', 'misma', 'solo', 'sola', 'fuera', 'adentro', 'afuera', 'abajo', 'arriba', 'cerca', 'encima', 'sobre', 'contra', 'medio', 'entre', 'hacia', 'junto', 'dentro', 'quieto', 'quieta', 'segura', 'seguro', 'nuestro', 'nuestra', 'vuestra', 'suyo', 'suya', 'tuyo', 'tuya', 'mía', 'mío', 'demasiado', 'justo', 'necesario', 'correcto', 'hecho', 'bueno', 'malo',
          'raro', 'extraño', 'obvio', 'difícil', 'fácil', 'tarde', 'temprano', 'largo', 'nuevo', 'oscuro', 'vacío', 'vacía'}

def sospechosa(en, es):
    if re.search(r'\b(Los|Las|los|las) (<<person\d>>)?<<(person|personsimple)>>', es) and not re.search(r'<<persons?\w*>>s\b', en): return 'plural'
    if re.search(r'<<\w*himself>>', es) and re.search(r'\bse \w+ <<\w*himself>>', es): return 'se+himself'
    if not NPC.search(en) or '<<o>>' in es or re.search(r'<<\w*o\b', es): return None
    for m in ADJ.finditer(es):
        w = m.group(1)
        if w in NO_ADJ or w.endswith(('ía', 'aba', 'ando', 'iendo')): continue
        return w
    return None

def main():
    aplicar = '--aplicar' in sys.argv
    d = json.load(open(OUT / 'lineas_es.json', encoding='utf-8'))
    n_art = 0; sos = []; cont = collections.Counter()
    for en, es in list(d.items()):
        nuevo, k = articulos(es)
        if k: n_art += k; d[en] = nuevo
        w = sospechosa(en, nuevo)
        if w: sos.append({'en': en, 'es': nuevo, 'adj': w}); cont[w] += 1
    print('artículos arreglados', n_art, '| líneas sospechosas', len(sos))
    print(cont.most_common(40))
    json.dump(sos, open(OUT / 'sospechosas.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    if aplicar:
        json.dump(d, open(OUT / 'lineas_es.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
        print('guardado')

if __name__ == '__main__':
    main()

"""Correcciones de gramática que vienen del inglés (el juego arma frases con orden inglés) — solo patrones seguros.
1) objeto "a ti" calcado del inglés: "Sam sonríe a ti" -> "Sam te sonríe", "mirar a ti" -> "mirarte",
   "mirando a ti" -> "mirándote". No toca "frente a ti", "se acerca a ti", "junto a ti", "gracias a ti" (correctos).
Uso: from gramatica import corregir"""
import re

# verbos que en español llevan el pronombre "te" (no "a ti") cuando el objeto eres tú
FINITOS = ['sonríe', 'sonríen', 'mira', 'miran', 'da', 'dan', 'entrega', 'entregan', 'ofrece', 'ofrecen', 'apunta', 'apuntan',
           'saluda', 'saludan', 'besa', 'besan', 'abraza', 'abrazan', 'observa', 'observan', 'toca', 'tocan', 'empuja', 'empujan',
           'agarra', 'agarran', 'llama', 'llaman', 'guiña', 'guiñan', 'grita', 'gritan', 'habla', 'hablan', 'dice', 'dicen',
           'muestra', 'muestran', 'lanza', 'lanzan', 'señala', 'señalan', 'sigue', 'siguen', 'ignora', 'ignoran', 'busca', 'buscan',
           'devuelve', 'devuelven', 'tiende', 'tienden', 'pregunta', 'preguntan', 'responde', 'responden', 'saca', 'sacan']
INFIN = {'mirar': 'mirarte', 'dar': 'darte', 'hablar': 'hablarte', 'decir': 'decirte', 'sonreír': 'sonreírte', 'mostrar': 'mostrarte',
         'entregar': 'entregarte', 'ofrecer': 'ofrecerte', 'ayudar': 'ayudarte', 'tocar': 'tocarte', 'besar': 'besarte',
         'abrazar': 'abrazarte', 'observar': 'observarte', 'saludar': 'saludarte', 'preguntar': 'preguntarte', 'buscar': 'buscarte'}
GERUN = {'mirando': 'mirándote', 'sonriendo': 'sonriéndote', 'dando': 'dándote', 'hablando': 'hablándote', 'señalando': 'señalándote',
         'observando': 'observándote', 'ofreciendo': 'ofreciéndote', 'mostrando': 'mostrándote', 'diciendo': 'diciéndote',
         'entregando': 'entregándote', 'gritando': 'gritándote', 'tocando': 'tocándote', 'apuntando': 'apuntándote'}
_W = r'(?<![\wáéíóúñ])'
_FIN = re.compile(_W + r'(?P<pre>(?:[Tt]e|[Ss]e|[Ll]o|[Ll]a|[Ll]e)\s+)?(?P<v>' + '|'.join(FINITOS) + r') a ti(?! mism)(?![\wáéíóúñ])', re.I)
_INF = re.compile(_W + r'(?P<v>' + '|'.join(INFIN) + r') a ti(?! mism)(?![\wáéíóúñ])')
_GER = re.compile(_W + r'(?P<v>' + '|'.join(GERUN) + r') a ti(?! mism)(?![\wáéíóúñ])')

def _fin(m):
    pre, v = m.group('pre') or '', m.group('v')
    if pre:   # "te mira a ti" (énfasis) o "se acerca": se deja igual
        return m.group(0)
    return ('Te ' + v.lower()) if v[0].isupper() else ('te ' + v)

def corregir(s):
    if ' a ti' not in s: return s
    s = _FIN.sub(_fin, s)
    s = _INF.sub(lambda m: INFIN[m.group('v')], s)
    s = _GER.sub(lambda m: GERUN[m.group('v')], s)
    # mayúscula al inicio de frase: "Te sonríe" si el verbo empezaba la oración
    s = re.sub(r'(^|[.!?¿¡"]\s*)te (' + '|'.join(FINITOS) + r')\b', lambda m: m.group(1) + 'Te ' + m.group(2), s)
    return s

# 2) objeto indirecto con macro: "dar <<him>> un servicio" (inglés "give him") -> "darle un servicio".
#    La macro se conserva en silencio (puede fijar el pronombre para las siguientes).
_IND = re.compile(r'(?<![\wáéíóúñ])(dar|decir|mostrar|enseñar|ofrecer|entregar|comprar|explicar|pedir)\s+(<<[a-zA-Z_]*him(?: [^<>]*)?>>)')

# 3) adjetivo sobre TI con la macro del NPC: "Estás tan concentrad<<o>>" -> "concentrad<<po>>" (<<o>> es el otro personaje)
_TU_O = re.compile(r'(?<![\wáéíóúñ])((?:[Ee]stás|[Ee]res|[Tt]e sientes|[Tt]e ves|[Qq]uedas|[Pp]areces|[Ee]stabas)(?: (?:tan|muy|demasiado|completamente|bastante))? [a-záéíóúñ]+)<<o>>')
# 4) "venirse" mal escrito por Qwen: "veniéndose"/"vieniéndote" -> "viniéndose"/"viniéndote"; "viéndose una carga" -> "soltando una carga"
_VEN = re.compile(r'(?<![\wáéíóúñ])v(?:e|ie)niénd(o(?:se|te|me|nos)?)')

def corregir_macros(cod):
    cod = _IND.sub(lambda m: f'<<silently>>{m.group(2)}<</silently>>{m.group(1)}le', cod)
    cod = _TU_O.sub(lambda m: m.group(1) + '<<po>>', cod)
    cod = _VEN.sub(lambda m: 'viniénd' + m.group(1), cod)
    cod = re.sub(r'(?<![\wáéíóúñ])viéndose (una|un) (carga|chorro)', r'soltando \1 \2', cod)
    return cod

if __name__ == '__main__':
    print(corregir_macros('asegúrate de dar <<nnpc_him "Quinn">> un servicio y decir <<phim>> algo.'))
    for t in ['Sam sonríe a ti.', 'Se acerca a ti y te mira.', 'Está frente a ti.', '<<He>> entrega a ti la llave.',
              'Quiere mirar a ti un rato.', 'Sigue mirando a ti.', 'Gracias a ti.', 'Te mira a ti.', '"Sonríe a ti."', 'Se aferra a ti.']:
        print(t, '->', corregir(t))

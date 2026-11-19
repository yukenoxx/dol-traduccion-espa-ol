"""Español de España -> latinoamericano en el texto de los pasajes (fuera de macros).
Vosotros -> ustedes con tabla exacta (los verbos con cambio de raíz no siguen una regla: encontráis -> encuentran).
Se aplica al armar (armar_nuevo.py) sobre el texto entre macros; una palabra pegada a una macro al final del tramo
("Inclinad<<o>>", "Esperad<<o>>") no se toca porque es la raíz de un participio."""
import re

# frases con "os" de objeto (no reflexivo) o que necesitan otro orden
FRASES = [
    (r'\bnotaros dos\b', 'notarlos a los dos'),
    (r'\bcomo os recordáis\b', 'como lo recuerdan'),
    (r'\b[Qq]ue os jodan\b', lambda m: m.group(0)[0] + 'ue los jodan'),
    (r'\bos tumba\b', 'los tumba'),
    (r'\bos lleva a\b', 'los lleva a'),
    (r'\bos molesta\b', 'los molesta'),
    (r'\bos guste\b', 'les guste'),
    (r'\bos digan\b', 'les digan'),
    (r'\bos separara\b', 'los separara'),
    (r'\bpar de pendientes\b', 'par de aretes'),
    (r'\busar pendientes\b', 'usar aretes'),
    (r'\b([Oo])s importa\b', lambda m: ('L' if m.group(1) == 'O' else 'l') + 'es importa'),
]

VERBOS = {
    # presente -áis
    'abandonáis': 'abandonan', 'abrazáis': 'abrazan', 'acercáis': 'acercan', 'arrastráis': 'arrastran',
    'aterrizáis': 'aterrizan', 'atrapáis': 'atrapan', 'besáis': 'besan', 'camináis': 'caminan', 'chilláis': 'chillan',
    'comenzáis': 'comienzan', 'completáis': 'completan', 'continuáis': 'continúan', 'dejáis': 'dejan',
    'empezáis': 'empiezan', 'encontráis': 'encuentran', 'escapáis': 'escapan', 'esperáis': 'esperan', 'estáis': 'están',
    'gritáis': 'gritan', 'lanzáis': 'lanzan', 'laváis': 'lavan', 'levantáis': 'levantan', 'limpiáis': 'limpian',
    'llegáis': 'llegan', 'lleváis': 'llevan', 'mezcláis': 'mezclan', 'miráis': 'miran', 'pasáis': 'pasan',
    'patináis': 'patinan', 'quedáis': 'quedan', 'quitáis': 'quitan', 'recordáis': 'recuerdan', 'respiráis': 'respiran',
    'saltáis': 'saltan', 'sentáis': 'sientan', 'separáis': 'separan', 'soltáis': 'sueltan', 'superáis': 'superan',
    'termináis': 'terminan', 'usáis': 'usan', 'voláis': 'vuelan', 'dais': 'dan', 'vais': 'van', 'disculpais': 'disculpan',
    # presente -éis / futuro / subjuntivo
    'caéis': 'caen', 'conocéis': 'conocen', 'debéis': 'deben', 'derritéis': 'derriten', 'escondéis': 'esconden',
    'extendéis': 'extienden', 'mantenéis': 'mantienen', 'movéis': 'mueven', 'permanecéis': 'permanecen',
    'queréis': 'quieren', 'tenéis': 'tienen', 'veis': 'ven', 'haréis': 'harán', 'experimentaréis': 'experimentarán',
    'intentéis': 'intenten', 'llevéis': 'lleven', 'peleeis': 'peleen', 'peleéis': 'peleen', 'separéis': 'separen',
    'hayáis': 'hayan',
    # presente -ís
    'compartís': 'comparten', 'decidís': 'deciden', 'huís': 'huyen', 'oís': 'oyen', 'reís': 'ríen', 'sonreís': 'sonríen',
    'reunís': 'reúnen', 'sacudís': 'sacuden', 'salís': 'salen', 'seguís': 'siguen', 'subís': 'suben',
    'sumergís': 'sumergen', 'venís': 'vienen', 'vestís': 'visten', 'cubríis': 'cubren', 'cubrís': 'cubren',
    # otros tiempos
    'deberíais': 'deberían', 'haríais': 'harían', 'hubierais': 'hubieran', 'pensabais': 'pensaban',
    'robarais': 'robaran', 'vivíais': 'vivían', 'estuvisteis': 'estuvieron', 'hicisteis': 'hicieron', 'fueis': 'fueron',
    'fuisteis': 'fueron', 'tuvisteis': 'tuvieron', 'eráis': 'eran', 'erais': 'eran', 'teníais': 'tenían', 'estabais': 'estaban',
    'hacíais': 'hacían', 'sois': 'son',
}
OTRAS = {
    # infinitivo + os
    'abrumaros': 'abrumarlos', 'sentaros': 'sentarse', 'complaceros': 'complacerlos', 'abrazaros': 'abrazarse',
    'enseñaros': 'enseñarles', 'veros': 'verlos', 'compensaros': 'compensarlos', 'alcanzaros': 'alcanzarlos',
    'ayudaros': 'ayudarlos', 'capturaros': 'capturarlos', 'separaros': 'separarlos', 'poneros': 'ponerles',
    'encontraros': 'encontrarlos', 'avergonzaros': 'avergonzarse', 'restringiros': 'restringirlos',
    'enviaros': 'enviarlos', 'notaros': 'notarlos',
    # imperativos
    'calmaos': 'cálmense', 'controlaos': 'contrólense', 'dispersaos': 'dispérsense', 'arrepentíos': 'arrepiéntanse',
    'desvestíos': 'desvístanse', 'venid': 'vengan', 'entregad': 'entreguen', 'entrad': 'entren', 'recordad': 'recuerden',
    'recoged': 'recojan', 'esperad': 'esperen', 'mirad': 'miren', 'haced': 'hagan',
    # posesivos y pronombre
    'vuestro': 'su', 'vuestra': 'su', 'vuestros': 'sus', 'vuestras': 'sus', 'vosotros': 'ustedes', 'vosotras': 'ustedes',
}
TODAS = {**VERBOS, **OTRAS}
_PAL = r'[A-Za-zÁÉÍÓÚáéíóúñÑüÜ]+'
_HAY = re.compile(r'(?i)vuestr|vosotr|\b(?:os|' + '|'.join(TODAS) + r')\b')

def _cap(orig, nuevo):
    return nuevo[0].upper() + nuevo[1:] if orig[0].isupper() else nuevo

# respaldo para verbos regulares que no están en la tabla (vigiláis -> vigilan, apartáis -> apartan, preparáis -> preparan).
# Los de cambio de raíz deben ir en VERBOS; los que caen aquí se anotan en NUEVOS para revisarlos.
_REG = re.compile(r'\b(' + _PAL + r'?)(áis|éis)\b(?!$)')
_NO_VERBO = {'dieciséis', 'veintiséis', 'jerséis', 'cartabóis'}
NUEVOS = set()
def _es_vos(w):
    return w.lower() in VERBOS or (re.search(r'(áis|éis)$', w.lower()) and w.lower() not in _NO_VERBO)
def _reg(m):
    w = m.group(0)
    if w.lower() in TODAS or w.lower() in _NO_VERBO or len(m.group(1)) < 2: return w
    NUEVOS.add(w.lower())
    return m.group(1) + ('an' if m.group(2) == 'áis' else 'en')

def ustedes(t):
    """Convierte un tramo de texto (sin macros). Devuelve el texto convertido."""
    if not (_HAY.search(t) or _REG.search(t) or 'pendientes' in t): return t
    for p, r in FRASES: t = re.sub(p, r, t)
    # "os" reflexivo/recíproco delante de un verbo de vosotros -> "se"
    t = re.sub(r'\b([Oo])s\s+(' + _PAL + r')\b(?!$)',
               lambda m: (('S' if m.group(1) == 'O' else 's') + 'e ' + m.group(2)) if _es_vos(m.group(2)) else m.group(0), t)
    t = re.sub(r'\b' + _PAL + r'\b(?!$)', lambda m: _cap(m.group(0), TODAS[m.group(0).lower()]) if m.group(0).lower() in TODAS else m.group(0), t)
    return _REG.sub(_reg, t)

if __name__ == '__main__':
    import sys; sys.stdout.reconfigure(encoding='utf-8')
    for x in ['Tú y Robin os laváis hasta que ambos estáis completamente limpios.', 'Os abrazáis con fuerza mientras empezáis.',
              '"¡Vosotros malditos debéis avergonzaros! Mirad lo que estáis haciendo a ', 'Es tan genuino como os recordáis, pero calienta vuestro corazón',
              'Nadie os molesta. Vais al auto', 'Bienvenid', 'Esperad', 'Esperad aquí.', 'Espero que os llevéis bien."', 'seis caros faros del país']:
        print(ustedes(x))

_LADO = re.compile(r'\b(izquierd|derech)([ao]) (mano|pata|pierna|nalga|mejilla|oreja|rodilla|muñeca|cadera|pie|brazo|muslo|hombro|pezón|pecho|ojo|tobillo|lado|ala|garra)\b')
def orden_lado(t):
    """"su derecha mano" -> "su mano derecha" (el adjetivo de lado va después del sustantivo)."""
    return _LADO.sub(lambda m: m.group(3) + ' ' + m.group(1) + m.group(2), t) if ('izquierd' in t or 'derech' in t) else t

# "correrse" (España, eyacular) -> "venirse" (decisión del usuario 2026-11-08). Solo formas pronominales; se excluyen
# usos de moverse ("se corre a un lado", "se corrió hacia...") y "se corre la voz".
VENIR = {
    'corro': 'vengo', 'corres': 'vienes', 'corre': 'viene', 'corremos': 'venimos', 'corren': 'vienen',
    'corrí': 'vine', 'corriste': 'viniste', 'corrió': 'vino', 'corrimos': 'vinimos', 'corrieron': 'vinieron',
    'corría': 'venía', 'corrías': 'venías', 'corrían': 'venían', 'correré': 'vendré', 'correrás': 'vendrás',
    'correrá': 'vendrá', 'correremos': 'vendremos', 'correrán': 'vendrán', 'correría': 'vendría', 'correrías': 'vendrías',
    'corra': 'venga', 'corras': 'vengas', 'corran': 'vengan', 'corriera': 'viniera', 'corrieras': 'vinieras',
    'corriendo': 'viniendo', 'correr': 'venir', 'corrido': 'venido',
}
_LEJOS = r'(?! (?:a un lado|hacia|para (?:allá|acá|atrás|un lado|que)|la voz|el rumor|detrás|hasta|lejos|por))'
_VEN1 = re.compile(r'\b([MmTtSs]e|[Nn]os) ((?:est(?:oy|ás|á|amos|án|aba|abas|aban)|vas? a|voy a|van a|vamos a|he|has|ha|hemos|han|había|habías|habían) )?(' + '|'.join(VENIR) + r')\b' + _LEJOS)
_VEN2 = {'correrme': 'venirme', 'correrte': 'venirte', 'correrse': 'venirse', 'corrernos': 'venirnos', 'córrete': 'vente',
         'córranse': 'vénganse', 'corriéndome': 'viniéndome', 'corriéndote': 'viniéndote', 'corriéndose': 'viniéndose',
         'corriéndonos': 'viniéndonos', 'Córrete': 'Vente', 'Córranse': 'Vénganse'}
_VEN2RE = re.compile(r'\b(' + '|'.join(_VEN2) + r')\b' + _LEJOS)
def venirse(t):
    if 'corr' not in t and 'Corr' not in t and 'córr' not in t and 'Córr' not in t: return t
    t = _VEN1.sub(lambda m: m.group(1) + ' ' + (m.group(2) or '') + VENIR[m.group(3)], t)
    return _VEN2RE.sub(lambda m: _VEN2[m.group(1)], t)

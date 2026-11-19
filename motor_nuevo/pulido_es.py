"""Pulido de estilo sobre el texto ya traducido de cada pasaje (último paso de armar_nuevo, antes de finales_es.json).
Solo toca patrones de diálogo seguros, que salen miles de veces y suenan a inglés:
  "Hola," <<he>> dice.      -> "Hola", dice.       (en español el sujeto sobra y la coma va fuera de las comillas)
  "Hola", dice <<he>>.      -> "Hola", dice.
  ..., <<He>> sonríe        -> ..., <<he>> sonríe  (mayúscula a mitad de frase)
  se eyacula                -> se viene
<<he>> solo imprime el pronombre (no cambia variables), así que quitarlo no afecta la lógica.
No se toca nada dentro de <<script>>/<<twinescript>>."""
import re
from solo_codigo import es_js

V = (r'dice|pregunta|responde|susurra|grita|añade|murmura|continúa|explica|contesta|insiste|exclama|suspira|gruñe|'
     r'ordena|admite|replica|advierte|anuncia|declara|comenta|interrumpe|sisea|gime|sugiere|repite|bromea|asegura|'
     r'jadea|ríe|se ríe|se burla|llama|ofrece|murmura|balbucea|tartamudea|chilla|resopla|canturrea|ronronea|espeta|'
     r'confiesa|pide|agrega|aclara|corrige|concluye|protesta|se queja|refunfuña|musita|observa|señala|sentencia|'
     r'dijo|preguntó|respondió|susurró|añadió|murmuró|gritó')
PRON = r'<<(?:he|He|bhe|bHe)>>'
R1 = re.compile(r'(["”])(\s*,?\s*)' + PRON + r' (' + V + r')\b')
R2 = re.compile(r'\b(' + V + r') <<(?:he|bhe|He|bHe)>>(?=[.,:;!?]| (?:en voz|mientras|con |sin |al |a la |entre|antes|después|suavemente|lentamente|en tono|de nuevo|otra vez|finalmente|rápidamente|bruscamente))')
# "diciéndole a <<him>> que" -> "diciéndole que" (el clítico ya lo dice); "al lado <<him>>" -> "a su lado"
R2b = re.compile(r'\b(\w+(?:le|les)) a <<(?:him|bhim)>>(?=[ .,;])')
R2c = re.compile(r'\bal lado (?:de )?<<(?:him|bhim)>>')
R3 = re.compile(r'(?<=[\wáéíóúñ!?…>])([.,])(["”]) (' + V + r')\b')
# "¡Oye!" dice -> "¡Oye!", dice
R3b = re.compile(r'([!?…])(["”]) (' + V + r')\b(?!s\b)')
R4 = re.compile(r'(?<=[a-záéíóúñ,;] )<<(b?)He>>')
R5 = re.compile(r'\bse eyacula\b')
# "A <<person>> se acerca" (artículo inglés que quedó) -> "<<Un>> <<person>> se acerca"
R6 = re.compile(r'(^|[.!?"”>] |>>)A ((?:<<(?:generatey?\d|person\d)>>)*)<<person>>', re.M)
# artículo fijo delante de <<person>> ("la <<person2>><<personsimple>>", "Un <<person2>><<person>>"): el género lo pone el widget
# mano con el lado guardado en inglés: "su $_hand mano" / "mano _args[0]" / "_args[0]-hand" -> "su mano <<print setup.es.lado(...)>>"
_LADO = r'(\$_hand|_hand|_args\[0\])'
R15a = re.compile(r'\b(su|tu) ' + _LADO + r'[- ](?:mano|hand)\b')
R15b = re.compile(r'\bmano ' + _LADO + r'(?!\w|\[|\.\w)')
R15c = re.compile(r'(?<![\w$.])' + _LADO + r'-(?:mano|hand)\b')
# "la piel de <<someones X>>" (<<someones>> ya imprime "su") -> "<<someones X>> piel"; plural: "<<someones X>>s manos"
R17 = re.compile(r'\b(el|la|los|las) ([a-záéíóúñ]+) de <<someones( [^<>]*)?>>')
# "<<combatPersons>> lengua penetra" (= "De la mujer lengua penetra") -> "La lengua <<combatpersons>> penetra"
R18 = re.compile(r'<<combatPersons>> (?:(el|la|los|las) )?(?!y\b|e\b|de\b|a\b|con\b|se\b|te\b|que\b)([a-záéíóúñ]{3,})\b')
R18b = re.compile(r'<<combatpersons>> (<<print setup\.es\.desc\([^()<>]*\.(penisdesc|breastsdesc|breastdesc)\)>>)')
_FEM = re.compile(r'(a|ión|dad|tud|ez|umbre)$')
# "Mueves tu X lejos de" (move away from) -> "Apartas tu X de"
R16 = re.compile(r'\bMueves (tus?|la|el|los|las) ((?:(?!lejos)(?:[^.<"]|\.(?=\w))){1,60}?) lejos de ')
R14 = re.compile(r'(?<![\w<])(de la|del|a la|al|El|el|La|la|Una|Un|una|un) ((?:<<(?:generatey?\d|person\d|loadNPC [^<>]*)>>)*)<<(person|personsimple)>>')
_ART = {'de la': '<<del>>', 'del': '<<del>>', 'a la': '<<al>>', 'al': '<<al>>', 'El': '<<El>>', 'La': '<<El>>', 'el': '<<el>>', 'la': '<<el>>',
        'Un': '<<Un>>', 'Una': '<<Un>>', 'un': '<<un>>', 'una': '<<un>>'}
# "<<Hes>> sorprendido" / "<<Hes>> una enfermera": falta el verbo (he's = él está / él es)
R7 = re.compile(r'<<(b?)([Hh])es>> (?=(?:un|una)\b)')
R8 = re.compile(r'<<(b?)([Hh])es>> (?=[a-záéíóúñ]+(?:ado|ada|ido|ida|ados|adas|idos|idas|ando|iendo)\b)')
# "solo/a" -> "sol<<po>>" (adjetivos que describen al jugador)
R9 = re.compile(r'\b([a-záéíóúñ]{2,})o/a\b')
# "Su el agarre" -> "Su agarre"
R10 = re.compile(r'\b([Ss]us?) (?:el|la|los|las) (?=[a-záéíóúñ])')
# descripciones del cuerpo de PNJ guardadas en inglés: se traducen al mostrarlas (setup.es.desc)
_D = r'(?:penisdesc|breastsdesc|breastdesc)'
_VAR = r'(?:\$|_|C\.npc\.)\w+(?:\[[^\]<>\n]*\]|\.(?!' + _D + r'\b)\w+)*'
R11 = re.compile(r'<<(?:print|=)\s*(' + _VAR + r'\.' + _D + r')\s*>>')
R12 = re.compile(r'(?<![\w.$])(' + _VAR + r'\.' + _D + r')\b(?!\.\w|[\w(\[])')
_TROZOS = re.compile(r'(<<.*?>>|\[\[.*?\]\]|<[^<>]*>)')
# adjetivo del jugador en masculino fijo en la NARRACIÓN ("Estás siendo cazado" -> "cazad<<po>>").
# Dentro de comillas no se toca: "¡Estás herido!" puede ser el jugador hablándole a un PNJ.
_VJ = (r'(?:[Ee]stás|[Ee]stés|[Ee]stabas|[Ee]starás|[Ee]stuvieras|[Ee]stuviste|[Ee]res|[Ee]ras|[Ss]eas|[Ss]erás|[Ff]uiste|'
       r'[Tt]e sientes|[Tt]e sentiste|[Tt]e ves|[Pp]areces|[Tt]e quedas|[Qq]uedas|[Tt]e quedaste|[Tt]e encuentras|[Tt]e notas|'
       r'[Tt]e pones|[Tt]e mantienes|[Tt]e despiertas|[Tt]e sientas|[Tt]e acuestas)')
_MODJ = (r'(?: (?:muy|demasiado|tan|bastante|completamente|totalmente|un poco|algo|siendo|más|menos|casi|aún|todavía|ya|'
         r'realmente|medio|lo suficientemente|sumamente|apenas|ahora|también|así de|igual de|no|tan solo|del todo))*')
_ADJ = (r'(?!demasiado\b|rápido\b|bajo\b|alto\b|medio\b|lado\b|estado\b|todo\b|resto\b|punto\b|cuarto\b|centro\b|frente\b)'
        r'([a-záéíóúñ]+?(?:ad|id|ech|uest|iert|ect|ent|ost|ich)o|listo|desnudo|nervioso|tranquilo|sucio|limpio|seguro|'
        r'quieto|ansioso|celoso|furioso|curioso|orgulloso|precioso|hermoso|lindo|guapo|bonito|tonto|loco|enfermo|vivo|'
        r'muerto|mojado|duro|flaco|gordo|delgado|tímido|indefenso|dispuesto|expuesto|malo|bueno|solo(?=[.,;:!?…]))')
R13 = re.compile(r'\b(' + _VJ + _MODJ + r' )' + _ADJ + r'\b(?![<\w/])')
R13b = re.compile(r'(<<po>>(?:,? (?:y|e|pero|aunque|aunque algo|y algo|y un poco|y muy|y completamente)) )' + _ADJ + r'\b(?![<\w/])')
_HABLA_PNJ = re.compile(r'\s*,?\s*(?:\0+\s*)?(?:' + V + r')\b(?!s\b)')
_COM = re.compile(r'("[^"]*"|“[^”]*”)')
_DATO = re.compile(r'^\s*(?:\w+|"\w+")\s*:|^\s*[{\[]')
BLOQ = re.compile(r'(<<(?:twine)?script>>.*?<</(?:twine)?script>>)', re.S)


def _texto(t, c):
    n = R1.sub(lambda m: m.group(1) + m.group(2) + m.group(3), t); c[0] += n != t; t = n
    n = R2.sub(r'\1', t); n = R2b.sub(r'\1', n); n = R2c.sub('a su lado', n); c[1] += n != t; t = n
    # "Hola," dice -> "Hola", dice   /  "Hola." dice -> "Hola", dice
    n = R3.sub(lambda m: m.group(2) + ', ' + m.group(3), t)
    n = R3b.sub(lambda m: m.group(1) + m.group(2) + ', ' + m.group(3), n); c[2] += n != t; t = n
    n = R4.sub(lambda m: '<<' + m.group(1) + 'he>>', t); c[3] += n != t; t = n
    n = R5.sub('se viene', t); c[4] += n != t; t = n
    n = R6.sub(lambda m: m.group(1) + m.group(2) + '<<Un>> <<person>>', t)
    n = R7.sub(lambda m: '<<' + m.group(1) + m.group(2) + 'e>> es ', n)
    n = R8.sub(lambda m: '<<' + m.group(1) + m.group(2) + 'e>> está ', n)
    # solo en líneas de texto: en datos de JavaScript ("description: 'Eres casto/a.'") <<po>> no se interpretaría
    n = '\n'.join(l if (es_js(l) or _DATO.search(l)) else R9.sub(lambda m: m.group(1) + '<<po>>', l) for l in n.split('\n'))
    n = R10.sub(lambda m: m.group(1) + ' ', n)
    n = R17.sub(lambda m: '<<silently>><<someones' + (m.group(3) or '') + '>><</silently>>' + ('sus ' if m.group(1) in ('los', 'las') else 'su ') + m.group(2), n)
    def _r18(m):
        art = m.group(1)
        if not art:
            pl = m.group(2).endswith('s')
            fem = bool(_FEM.search(m.group(2).rstrip('s'))) and m.group(2) not in ('mano',) or m.group(2) in ('mano', 'manos')
            art = ('las' if fem else 'los') if pl else ('la' if fem else 'el')
        return art.capitalize() + ' ' + m.group(2) + ' <<combatpersons>>'
    n = R18.sub(_r18, n)
    n = R18b.sub(lambda m: ('los ' if m.group(2) == 'breastsdesc' else 'el ') + m.group(1) + ' <<combatpersons>>', n)
    n = R16.sub(lambda m: 'Apartas ' + m.group(1) + ' ' + m.group(2) + ' de ', n)
    if 'mano' in n or 'hand' in n:
        lado = lambda v: '<<print setup.es.lado(' + v + ')>>'
        n = '\n'.join(l if (es_js(l) or _DATO.search(l) or l.lstrip().startswith('<<set')) else
                      R15c.sub(lambda m: 'mano ' + lado(m.group(1)),
                               R15b.sub(lambda m: 'mano ' + lado(m.group(1)),
                                        R15a.sub(lambda m: m.group(1) + ' mano ' + lado(m.group(2)), l)))
                      for l in n.split('\n'))
    n = '\n'.join(l if (es_js(l) or _DATO.search(l)) else R14.sub(lambda m: m.group(2) + _ART[m.group(1)] + ' <<' + m.group(3) + '>>', l)
                  for l in n.split('\n')); c[4] += n != t; t = n
    def _gen(l):
        if es_js(l) or _DATO.search(l) or '`' in l: return l
        tr = _TROZOS.split(l)
        txt = ''.join('\0' * len(x) if i % 2 else x for i, x in enumerate(tr))   # macros/etiquetas tapadas
        com = [False] * len(txt)
        for m in _COM.finditer(txt):
            # cita de un PNJ ("...", dice / "...", <<he>> pregunta): ahí "estás" es el jugador
            if _HABLA_PNJ.match(txt, m.end()): continue
            for j in range(m.start(), m.end()): com[j] = True
        out, pos = [], 0
        for m in R13.finditer(txt):
            if com[m.start()] or '\0' in m.group(0): continue
            a = m.start(2); out.append(l[pos:a] + m.group(2)[:-1] + '<<po>>'); pos = m.end(2)
        if not out: return l
        l = ''.join(out) + l[pos:]
        # adjetivos coordinados: "parad<<po>> afuera, rodeado" no (otro sujeto posible); "quiet<<po>> y sorprendido" sí
        return R13b.sub(lambda m: m.group(1) + m.group(2)[:-1] + '<<po>>', l)
    if re.search(r'[Ee]st|[Ee]res|[Ee]ras|[Ss]eas|[Ss]erás|[Ff]uiste|[Tt]e |[Pp]areces|[Qq]uedas', t):
        n = '\n'.join(_gen(l) for l in t.split('\n')); c[4] += n != t; t = n
    if 'desc' in t:
        f = lambda m: '<<print setup.es.desc(' + m.group(1) + ')>>'
        n = R11.sub(f, t)
        n = '\n'.join(l if (es_js(l) or _DATO.search(l)) else
                      ''.join(x if i % 2 else R12.sub(f, x) for i, x in enumerate(_TROZOS.split(l)))
                      for l in n.split('\n'))
        c[4] += n != t; t = n
    return t


def pulir(cod):
    """Devuelve (texto, [pasajes cambiados por regla])."""
    c = [0] * 5
    partes = BLOQ.split(cod)
    for i in range(0, len(partes), 2): partes[i] = _texto(partes[i], c)
    return ''.join(partes), c


if __name__ == '__main__':
    import sys; sys.stdout.reconfigure(encoding='utf-8')
    for s in ['"Hola," <<he>> dice. "Ven."', '"¿Qué?" <<he>> pregunta.', '"Los ruidos son adorables," dice <<he>>, sonriendo.',
              'Gwylan se sienta, <<He>> llora.', '"Ya." <<He>> se va.', '<<He>> jadea mientras <<he>> se eyacula.',
              '<<script>>"a," <<he>> dice<</script>>', '"Fue intenso", <<he>> dice. "Eso es todo."']:
        print(s, '->', pulir(s)[0])

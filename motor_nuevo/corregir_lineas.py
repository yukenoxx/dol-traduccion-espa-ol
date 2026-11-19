"""Motor nuevo — paso 3: corrige las líneas con macros en medio de la oración.
1) Prepasada determinista: posesivos (<<his>> y familia) -> "su"/"sus" según el sustantivo inglés que sigue,
   "del su"/"la su" -> "de su"/"su".
2) Qwen (por lotes, retomable) para las líneas que aún tienen macros de pronombre/persona que cortan la frase.
   Validación: mismas macros "de código", mismas etiquetas HTML y variables que el original.
Uso: python corregir_lineas.py --contar | --qwen
Salida: salida/lineas_es.json {en_linea: es_linea}"""
import re, json, sys, time, argparse, os
from solo_codigo import codigo_igual, literales_ok, marcas_ok, logica_igual
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'revisor'))
OUT = Path(__file__).resolve().parent / 'salida'

POSES = re.compile(r'<<(his|His|bhis|bHis|childhis|childHis|farm_his|farm_His|steed_his|pinchhis|pinchHis|orphanHawkhis|orphanHawkHis|nnpc_his|nnpc_His)(\s[^<>]*)?>>')
FAM = r'(?:b|child|nnpc_|farm_|steed_|pinch|orphanHawk|p)?'
MAC_TEXTO = re.compile(r'<<(' + FAM + r'(?:he|He|him|Him|himself|hes|Hes|hers|she|She|her|Her|herself|shes|Shes)|person\d?|personsimple|persons|personssimple|girl|boy|lass|bitch|beasttype|beasttypes|beastsplural|wife|sister|monk|priest|sir|mum|father|their|pcpetname|ppackbrother)\b[^<>]*>>')
NUEVAS = re.compile(r'<<' + FAM + r'(?:lo|Lo|o|un|Un|el|El|del|Del|al|Al)(?:\s[^<>]*)?>>|<<(?:po|pun|pel)>>')

def plural(palabra):
    p = palabra.lower()
    if p in ('pants', 'trousers', 'shorts', 'jeans', 'panties', 'glasses', 'tights', 'leggings', 'clothes', 'eyes', 'hands', 'feet', 'lips', 'breasts', 'legs', 'arms', 'thighs', 'hips', 'fingers', 'knees', 'cheeks', 'teeth'): return True
    if p in ('his', 'is', 'was', 'has', 'this', 'its', 'pelvis', 'penis', 'clitoris', 'anus', 'ass', 'dress', 'class', 'glass', 'torso', 'chaos', 'boss', 'kiss', 'mess', 'bus'): return False
    return p.endswith('s') and not p.endswith('ss')

def prepasada(en, es):
    """Reemplaza los posesivos por su/sus alineando con el inglés (mismo orden de macros)."""
    en_m = list(POSES.finditer(en))
    if not en_m: return es
    sig = []
    for m in en_m:
        w = re.match(r"\s*(?:<<[^<>]*>>\s*)*([A-Za-z'-]+)", en[m.end():])
        sig.append(plural(w.group(1)) if w else False)
    k = 0
    def rep(m):
        nonlocal k
        pl = sig[k] if k < len(sig) else False; k += 1
        cap = m.group(1)[-3:-2].isupper() or m.group(1)[0].isupper() and m.group(1) in ('His',)
        cap = m.group(1) in ('His', 'bHis', 'childHis', 'farm_His', 'pinchHis', 'orphanHawkHis', 'nnpc_His')
        return ('Sus' if pl else 'Su') if cap else ('sus' if pl else 'su')
    es = POSES.sub(rep, es)
    es = re.sub(r'\bdel (sus?)\b', r'de \1', es); es = re.sub(r'\bal (sus?)\b', r'a \1', es)
    es = re.sub(r'\b(el|la|los|las) (sus?)\b', r'\2', es)
    es = re.sub(r'\bsus? (su|sus|el|la|los|las) ', lambda m: m.group(0).split(' ')[0] + ' ', es)
    return es

def necesita_qwen(es):
    return bool(MAC_TEXTO.search(es))

CTRL = re.compile(r'<<(/?(?:if|else|elseif|switch|case|default|for|link|button|silently|nobr|capture|replace|append|prepend|addclass|removeclass|linkreplace|linkappend|actionstentacleadvcheckbox))\b')

def orden(s):
    """Macros de control en orden (no se pueden mover ni perder)."""
    return [m.group(1) for m in CTRL.finditer(s)]

def esqueleto_ok(en, es):
    """Bordes de sintaxis iguales: `clave: \\`` al inicio, `\\`,` / `)>>` al final, mismas comillas invertidas, sin basura JSON."""
    if es.count('`') != en.count('`') or re.search(r'\*\*/?json|\}\]\}|\{"i"', es): return False
    fin = re.search(r'[`)\]};,]+\s*$', en); fin_es = re.search(r'[`)\]};,]+\s*$', es)
    if (fin.group(0).strip() if fin else '') != (fin_es.group(0).strip() if fin_es else ''): return False
    ini = re.match(r'^\s*\w+\s*:\s*`', en)
    if ini and not es.lstrip().startswith(ini.group(0).strip()): return False
    return orden(en) == orden(es)

def _pron(s, base):
    """Cuenta macros <<Xbase ...>> por (prefijo, argumento): <<blo>>, <<nnpc_lo "Robin">>, <<him>>..."""
    c = {}
    for m in re.finditer(r'<<(\w*?)' + base + r'(\s+[^<>]*)?>>', s, re.I):
        k = (m.group(1).lower(), (m.group(2) or '').strip()); c[k] = c.get(k, 0) + 1
    return c

def lo_ok(en, es):
    """<<lo>> (lo/la) es objeto directo: solo puede salir de un <<him>> del inglés. Qwen lo usaba como "su" o como sujeto
    ("<<nnpc_lo "Whitney">> mascota", "<<blo>> asoma"): con más <<lo>> que <<him>> la línea se rechaza."""
    him = _pron(en, 'him')
    return all(n <= him.get(k, 0) for k, n in _pron(es, 'lo').items())

# español de España -> latinoamericano (follar y sus formas; folleto/follaje no se tocan)
_FOLLAR = {'follar': 'coger', 'follarte': 'cogerte', 'follarme': 'cogerme', 'follarla': 'cogerla', 'follarlo': 'cogerlo',
           'follarlas': 'cogerlas', 'follarlos': 'cogerlos', 'follarle': 'cogerle', 'follararte': 'cogerte', 'cogerarte': 'cogerte',
           'folla': 'coge', 'follas': 'coges', 'follan': 'cogen', 'follamos': 'cogemos', 'follo': 'cojo', 'folle': 'coja',
           'follen': 'cojan', 'follé': 'cogí', 'folló': 'cogió', 'follaste': 'cogiste', 'follaron': 'cogieron', 'follaba': 'cogía',
           'follabas': 'cogías', 'follaban': 'cogían', 'follando': 'cogiendo', 'follado': 'cogido', 'follada': 'cogida',
           'follados': 'cogidos', 'folladas': 'cogidas', 'follará': 'cogerá', 'follaré': 'cogeré', 'follarás': 'cogerás',
           'follaría': 'cogería', 'follara': 'cogiera', 'follaras': 'cogieras', 'fóllame': 'cógeme', 'fóllate': 'cógete',
           'fóllatela': 'cógetela', 'fóllala': 'cógela', 'fóllalo': 'cógelo', 'follale': 'cógele', 'follándote': 'cogiéndote',
           'folles': 'cojas', 'follear': 'coger', 'follemos': 'cojamos', 'follarás': 'cogerás',
           'follándome': 'cogiéndome', 'follándola': 'cogiéndola', 'follándolo': 'cogiéndolo', 'follador': 'cogedor',
           'vosotros': 'ustedes', 'vosotras': 'ustedes', 'gilipollas': 'pendejo',
           'polla': 'verga', 'pollas': 'vergas', 'chupapollas': 'chupavergas', 'pollón': 'vergota'}
_LAT_PAL = {'coche': 'auto', 'coches': 'autos', 'crío': 'mocoso', 'críos': 'mocosos', 'quid': 'libras'}
# palabras que cambian de género: se cambia también el artículo/contracción de adelante
_LAT_GEN = [('maletero', 'cajuela', 'maleteros', 'cajuelas'), ('ordenador', 'computadora', 'ordenadores', 'computadoras')]
_ART_F = {'el': 'la', 'El': 'La', 'un': 'una', 'Un': 'Una', 'del': 'de la', 'Del': 'De la', 'al': 'a la', 'Al': 'A la',
          'los': 'las', 'Los': 'Las', 'unos': 'unas', 'este': 'esta', 'ese': 'esa', 'aquel': 'aquella', 'nuevo': 'nueva', 'viejo': 'vieja'}
def latam_vocab(s):
    if not re.search(r'coche|crío|quid|maleter|ordenador', s): return s
    for m, f, mp, fp in _LAT_GEN:
        s = re.sub(r'\b(\w+) (' + m + r'|' + mp + r')\b', lambda x: (_ART_F.get(x.group(1), x.group(1))) + ' ' + (fp if x.group(2) == mp else f), s)
        s = re.sub(r'\b' + mp + r'\b', fp, s); s = re.sub(r'\b' + m + r'\b', f, s)
        s = re.sub(r'\b(' + f + r's?) (nuev|viej|abiert|cerrad|vací|llen|portátil)o(s?)\b', r'\1 \2a\3', s).replace('portátila', 'portátil')
    def r(x):
        w = x.group(0); n = _LAT_PAL.get(w.lower())
        return w if not n else (n[0].upper() + n[1:] if w[0].isupper() else n)
    return re.sub(r'\b(?:coches?|críos?|quid)\b', r, s, flags=re.I)

def latam(s):
    s = latam_vocab(s)
    # Qwen confunde "cums" con "se venga" (vengarse): en indicativo es "se viene" / "se vienen"
    if 'se veng' in s:
        s = re.sub(r'(?<![\wáéíóúñ])((?:mientras|y|cuando|antes de que|al tiempo que|justo cuando)(?: <<[a-zA-Z_]*he[^<>]*>>)?) se venga(n?)(?![\wáéíóúñ])',
                   lambda m: m.group(1) + ' se viene' + m.group(2), s)
    def r(m):
        w = m.group(0); n = _FOLLAR.get(w.lower())
        if not n: return w
        return n[0].upper() + n[1:] if w[0].isupper() else n
    return re.sub(r'\b[A-Za-zÁÉÍÓÚáéíóúñÑ]+\b', r, s) if re.search(r'foll|vosotr|gilipoll|cogerarte|poll', s, re.I) else s

def _norm_mac(m):
    """<<= ...>> / <<print ...>>: las cadenas se muestran en pantalla y se pueden traducir; se compara el resto del código."""
    if re.match(r'<<(=|-|print)\s', m): return re.sub(r'(["\'`])(?:\\.|(?!\1).)*\1', '"S"', m)
    return m

def firma(s):
    """Lo que debe conservarse: macros que no son de texto, etiquetas HTML y variables."""
    macs = [_norm_mac(m) for m in re.findall(r'<<[^<>]*>>', s) if not MAC_TEXTO.fullmatch(m) and not NUEVAS.fullmatch(m) and not POSES.fullmatch(m)]
    tags = re.findall(r'</?\w+[^<>]*>', re.sub(r'<<[^<>]*>>', '', s))
    vars_ = re.findall(r'(?<![\w<])[$_][A-Za-z]\w*(?:\.\w+)*', re.sub(r'<<[^<>]*>>', '', s))
    return sorted(macs), sorted(tags), sorted(vars_)

SISTEMA = '''Eres traductor profesional del videojuego para adultos "Degrees of Lewdity" (todos los personajes son mayores de 18).
Recibes líneas del código del juego: el original en inglés ("en") y un borrador en español ("es") que mezcla traducción con
macros <<...>>. Devuelve cada línea en ESPAÑOL LATINOAMERICANO natural, fiel al inglés, con estas macros (imprimen español):
- <<he>>/<<He>> = él/ella. En español el sujeto suele omitirse: quítalo si el verbo ya lo dice ("<<He>> smiles" -> "Sonríe").
- <<him>> = él/ella tras preposición ("con <<him>>"). Como objeto directo usa <<lo>>/<<Lo>> (lo/la) ANTES del verbo: "You kiss <<him>>" -> "<<Lo>> besas".
  Objeto indirecto: "le". <<himself>> = "sí mismo/a" o un verbo reflexivo con "se".
- Concordancia con esa persona: <<o>> = o/a (adjetivos: "cansad<<o>>"), <<un>>/<<Un>> = un/una, <<el>>/<<El>> = el/la, <<del>> = del/de la, <<al>> = al/a la.
- <<person>> = "mujer delgada"/"hombre corpulento" (sin artículo): "a <<person>>" -> "<<un>> <<person>>", "the <<person>>" -> "<<el>> <<person>>".
- <<persons>> = "de la mujer delgada"/"del hombre corpulento": "the <<persons>> hand" -> "la mano <<persons>>".
- <<girl>> = chica/chico. <<beasttype>> = nombre del animal.
- Si la macro lleva prefijo (b, p, nnpc_, child, farm_...) usa el mismo prefijo en las nuevas: <<bhe>> -> <<blo>>, <<bo>>, <<bun>>; <<nnpc_he "Robin">> -> <<nnpc_lo "Robin">>, <<nnpc_o "Robin">>.
- Adjetivos sobre el jugador ("you"): <<po>> = o/a según su género ("estás cansad<<po>>"), <<pun>> = un/una, <<pel>> = el/la.
Conserva EXACTAMENTE todas las demás macros (<<stress 5>>, <<person1>>, <<print ...>>...), etiquetas HTML y variables $x/_x, en el mismo orden.
Los nombres propios (Winter, River, Robin, Whitney, Briar, Mickey, Doren...) nunca se traducen. Segunda persona del jugador en tú. "says" = "dice". Vocabulario latinoamericano: NUNCA vosotros/os/vuestro (usa ustedes/se/su) ni "follar" (el sexo es "coger") ni "correrse" (eyacular es "venirse"); auto, lentes, calzones.
GLOSARIO de ropa y joyas: earrings = aretes (nunca "pendientes"); stud earrings = aretes de botón; hoops = arracadas; pendant = colgante; ring = anillo; carat/ct = quilates (0.5ct = 0,5 quilates); aquamarine = aguamarina; spinel = espinela; tanzanite = tanzanita; topaz = topacio; sapphire = zafiro; classy = elegante; pretty = bonito; panties = calzones; bra = brasier; trainers/sneakers = tenis.
Conserva CADA comilla " del inglés en su lugar, aunque el diálogo abra o cierre en otra línea y parezca desbalanceado.
Los diálogos entre comillas invertidas `...` (elementos de listas del código) TAMBIÉN se traducen: deja iguales las comillas invertidas, comas, corchetes y las macros como <<= either("...")>>; traduce el texto entre comillas de either().
<<lo>> (lo/la) SOLO reemplaza un <<him>> del inglés usado como objeto directo; "his" es "su" (nunca <<lo>>) y el sujeto nunca es <<lo>>.
OBLIGATORIO: todo adjetivo o participio que describa a una persona de las macros lleva <<o>> (o la variante con su prefijo):
"<<He>> looks disappointed" -> "<<He>> parece decepcionad<<o>>"; "<<he>> goes red" -> "se pone roj<<o>>"; "the <<person>> is tired" -> "<<el>> <<person>> está cansad<<o>>".
Tras preposición NUNCA <<lo>>: "gifts for <<him>>" -> "regalos para <<him>>". "cum"/"cums" = "venirse/se viene" (no "eyacular", salvo que diga ejaculate).
Ejemplo: en: "You kiss <<him>> and <<he>> blushes." -> es: "<<Lo>> besas y se sonroja."
Responde SOLO JSON: {"t":[{"i":número,"es":"línea corregida"}]}'''
REVISION = '''REVISIÓN: el "es" ya es una traducción con posibles errores. Corrígelo:
- Todo adjetivo/participio que describe a la persona de las macros (él/ella, <<person>>, Whitney, Robin...) termina en <<o>> (o con su prefijo):
  "sorprendid<<o>>", "satisfech<<o>>", "se pone roj<<o>>", "parece incómod<<o>>". Si describe al jugador ("you") usa <<po>>.
- <<person>> es UNA persona: nunca "Los/Las <<person>>"; usa <<el>>/<<El>> <<person>> y el verbo en singular.
- <<personN>> (person1, person2...) no imprime nada: déjalo justo antes de <<el>>/<<un>> ("<<person1>><<el>> <<person>>").
- No pongas <<himself>> después de un verbo con "se" ("se endurece <<himself>>" -> "se arma de valor").
- El borrador se armó por pedazos: si quedó una palabra en inglés, un verbo mal conjugado ("seguid", "se arrastran" cuando eres tú)
  o la frase no tiene sentido, retradúcela completa desde el inglés.
- Nunca escribas "él"/"ella" fijo para una persona de las macros: usa <<he>>/<<He>> (o con su prefijo), o omite el sujeto.
- Los nombres propios sin macro (Poppy, Bailey...) conservan el género que ya trae el borrador.
- Gramática ESPAÑOLA, no inglesa: "sonríe a ti" -> "te sonríe"; "dar <<him>> algo" -> "darle algo"; no repitas el sujeto
  en cada frase ("Él... Él..."); el adjetivo va después del sustantivo; "<<person>> con sobrepeso mujer" -> orden natural.
- "you" es UNA persona (el jugador): tú, nunca ustedes ("sean pacientes" -> "ten paciencia"), salvo que el inglés hable a un grupo.
- Expresiones hechas por su equivalente latino, no palabra por palabra ("Aren't you a cutie!" -> "¡Pero qué lindura!",
  "get the hang of it" -> "agarrarle la onda").
- Si el "es" ya está bien, devuélvelo IGUAL. No resumas, no agregues ni quites información.'''
BLOQUES = '''LÍNEAS CON CONDICIONES: el "es" es un borrador armado por pedazos; tradúcelo bien desde el inglés.
- <<if ...>>, <<elseif ...>>, <<else>>, <</if>>, <<switch>>, <<case>>, <<link>>... se copian IGUALES y en el MISMO orden.
- Cada rama (lo que va entre <<if>> y <<else>>, etc.) debe encajar con el texto de antes y de después, en español natural.
- Dentro de <<= either("...")>> o <<print "...">> traduce solo el texto entre comillas; no toques <<set>>, <<run>> ni nombres de variables.
- Las partes del cuerpo del jugador (<<penis>>, <<pussy>>, <<bottom>>, <<breasts>>) ya imprimen sustantivo + adjetivos en español:
  pene/pito/miembro (masculino), vagina/vulva/concha (femenino), culo/trasero (masculino), pechos/pezones (masculino plural).'''
SCHEMA = {'type': 'object', 'properties': {'t': {'type': 'array', 'items': {'type': 'object', 'properties': {
    'i': {'type': 'integer'}, 'es': {'type': 'string'}}, 'required': ['i', 'es']}}}, 'required': ['t']}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--contar', action='store_true'); ap.add_argument('--qwen', action='store_true')
    ap.add_argument('--max', type=int, default=12); ap.add_argument('--chars', type=int, default=2200); ap.add_argument('--limite', type=int, default=0)
    ap.add_argument('--rehacer', default='')
    ap.add_argument('--entrada', default='lineas_qwen.json')
    ap.add_argument('--todas', action='store_true', help='mandar a Qwen todas las líneas (borradores armados por pedazos)')
    a = ap.parse_args()
    items = json.load(open(OUT / a.entrada, encoding='utf-8'))
    sal = OUT / 'lineas_es.json'; hecho = json.load(open(sal, encoding='utf-8')) if sal.exists() else {}
    det, cola = 0, []
    for x in items:
        es = prepasada(x['en'], x['es'])
        if a.todas or necesita_qwen(es): cola.append({'en': x['en'], 'es': es})
        else:
            det += 1
            hecho.setdefault(x['en'], es)
    def guardar():
        # escritura atómica: si se corta el proceso (PARAR_QWEN.bat) el archivo nunca queda a medias
        tmp = sal.with_suffix('.tmp')
        with open(tmp, 'w', encoding='utf-8') as f: json.dump(hecho, f, ensure_ascii=False, indent=0)
        # Windows no deja reemplazar un archivo que otro programa está leyendo (armar_nuevo, revisar_qwen): reintenta
        for k in range(60):
            try: os.replace(tmp, sal); return
            except PermissionError: time.sleep(2)
        print('aviso: no pude guardar lineas_es.json (sigue en lineas_es.tmp)', flush=True)
    guardar()
    pend =[x for x in cola if x['en'] not in hecho]
    sistema = SISTEMA
    if a.todas:
        sistema = SISTEMA.replace('Responde SOLO JSON', BLOQUES + '\nResponde SOLO JSON')
    if a.rehacer:  # segunda vuelta: líneas que la auditoría marcó (ya traducidas, se revisan)
        # retomable: las líneas ya revisadas en esta pasada quedan en <rehacer>.hecho (una por línea, en JSON)
        prog = Path(a.rehacer + '.hecho'); ya = set()
        if prog.exists():
            for l0 in open(prog, encoding='utf-8'):
                try: ya.add(json.loads(l0))
                except Exception: pass
        pend = [{'en': x['en'], 'es': hecho.get(x['en'], x['es'])} for x in json.load(open(a.rehacer, encoding='utf-8')) if x['en'] not in ya]
        sistema = SISTEMA.replace('Responde SOLO JSON', REVISION + '\nResponde SOLO JSON')
    print(f'líneas {len(items)} | resueltas sin Qwen {det} | para Qwen {len(cola)} (pendientes {len(pend)}) | palabras {sum(len(x["en"].split()) for x in pend)}', flush=True)
    if a.contar or not a.qwen: return
    import revisor as R
    cfg = json.load(open(R.CONFIG, encoding='utf-8')) | {'num_ctx': 6144, 'num_predict': 3500}
    if a.limite: pend = pend[:a.limite]
    t0 = time.time(); n = ok = mal = 0
    lote, chars = [], 0
    def macros_perdidas(antes, nuevo):  # en revisión no se quita ni cambia ninguna macro (<<he>> -> "él" rompe el género)
        import collections
        ca = collections.Counter(m.lower() for m in re.findall(r'<<[^>]*>>', antes))
        cn = collections.Counter(m.lower() for m in re.findall(r'<<[^>]*>>', nuevo))
        return bool(ca - cn)
    def enviar(lote):
        nonlocal n, ok, mal
        cuerpo = [{'i': k, 'en': x['en'], 'es': x['es']} for k, x in enumerate(lote)]
        try:
            r = R.ollama(cfg, [{'role': 'system', 'content': sistema}, {'role': 'user', 'content': json.dumps(cuerpo, ensure_ascii=False)}], SCHEMA)
            res = json.loads(r['message']['content']).get('t', [])
        except Exception as ex:
            print('error lote:', ex, flush=True); return
        for o in res:
            k = o.get('i')
            if not (isinstance(k, int) and 0 <= k < len(lote) and isinstance(o.get('es'), str)): continue
            x = lote[k]; es = o['es'].strip()
            es = latam(re.sub(r'[«»]', '"', es))
            if firma(es) == firma(x['en']) and esqueleto_ok(x['en'], es) and lo_ok(x['en'], es) and codigo_igual(x['en'], es) and literales_ok(x['en'], es) and marcas_ok(x['en'], es) and logica_igual(x['en'], es) and not POSES.search(es) and len(es) > 0.4 * len(x['es']) \
                    and not (a.rehacer and macros_perdidas(x['es'], es)):
                hecho[x['en']] = es; ok += 1
            else:
                mal += 1
                if True:  # para poder darles otra vuelta después (rescatar_rechazadas.py)
                    with open((a.rehacer or str(OUT / a.entrada)) + '.rechazadas', 'a', encoding='utf-8') as fr:
                        fr.write(json.dumps({'en': x['en'], 'es': x['es'], 'qwen': es}, ensure_ascii=False) + '\n')
        n += len(lote)
        guardar()
        if a.rehacer:
            with open(a.rehacer + '.hecho', 'a', encoding='utf-8') as fp:
                for x in lote: fp.write(json.dumps(x['en'], ensure_ascii=False) + '\n')
        el = time.time() - t0
        print(f'{n}/{len(pend)}  ok {ok} rechazadas {mal}  {n/el:.2f} lín/s  restante ~{(len(pend)-n)/(n/el)/3600:.1f} h', flush=True)
    for x in pend:
        if lote and (len(lote) >= a.max or chars + len(x['en']) + len(x['es']) > a.chars):
            enviar(lote); lote, chars = [], 0
        lote.append(x); chars += len(x['en']) + len(x['es'])
    if lote: enviar(lote)
    print('listo', flush=True)

if __name__ == '__main__':
    main()

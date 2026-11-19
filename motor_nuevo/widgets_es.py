"""Motor nuevo — paso 2: macros (widgets) que imprimen español.
1) Reescribe las salidas en inglés de los widgets de pronombres existentes (he/his/him/himself/hes/hers y familias
   b, child, nnpc_, farm_, steed_, pinch, orphanHawk, p) -> él/ella, su, etc.
2) Genera un pasaje nuevo "Widgets Espanol" con macros de concordancia por familia:
   <<lo>> lo/la/le, <<o>> o/a/e, <<un>> un/una/une, <<el>> el/la/le, <<del>>, <<al>> y <<po>> (género del jugador).
Uso: from widgets_es import aplicar_pronombres, pasaje_nuevo"""
import re

FAMILIAS = {  # prefijo -> widget base de sujeto
    '': 'he', 'b': 'bhe', 'child': 'childhe', 'nnpc_': 'nnpc_he', 'farm_': 'farm_he', 'steed_': 'steed_he',
    'pinch': 'pinchhe', 'orphanHawk': 'orphanHawkhe', 'p': 'pshe', 'a': 'ahe',
}
# widgets de pronombres con nombre fuera del patrón (prefijo + he/his/...)
ESPECIALES = {'pcGenderher': ('his', False), 'bhisnext': ('his', False)}
# salida inglesa -> español, según el rol del widget
ROLES = {
    'he':      {'he': 'él', 'she': 'ella', 'it': 'él', 'one': 'elle', 'they': 'ellos'},
    'him':     {'him': 'él', 'her': 'ella', 'it': 'él', 'one': 'elle', 'them': 'ellos'},
    'his':     {'his': 'su', 'her': 'su', 'its': 'su', "one's": 'su', 'their': 'su'},
    'hers':    {'his': 'suyo', 'hers': 'suya', 'its': 'suyo', "one's": 'suyo', 'theirs': 'suyo'},
    'himself': {'himself': 'sí mismo', 'herself': 'sí misma', 'itself': 'sí mismo', 'oneself': 'sí misme', 'themself': 'sí misme', 'themselves': 'sí mismos'},
    'hes':     {"he's": 'él', "she's": 'ella', "it's": 'él', "one's": 'elle', "they're": 'ellos'},
}

def rol_de(nombre):
    if nombre in ESPECIALES: return ESPECIALES[nombre]
    base = re.sub(r'^(b|child|nnpc_|farm_|steed_|pinch|orphanHawk|p|a)(?=[hHsS])', '', nombre)
    m = {'he': 'he', 'she': 'he', 'him': 'him', 'her': 'him', 'his': 'his', 'hers': 'hers', 'himself': 'himself',
         'herself': 'himself', 'hes': 'hes', 'shes': 'hes'}.get(base.lower())
    return m, base[:1].isupper()

def aplicar_pronombres(nombre, cuerpo):
    """cuerpo = código del widget en inglés. Devuelve el código con las salidas en español (o None si no aplica)."""
    rol, mayus = rol_de(nombre)
    if not rol: return None
    tabla = ROLES[rol]
    def rep(m):
        q, txt = m.group(1), m.group(2)
        es = tabla.get(txt.lower())
        if es is None: return m.group(0)
        if txt[:1].isupper(): es = es[:1].upper() + es[1:]
        return f'{q}{es}{q}'
    # solo literales asignados a _text_output (no tocar comparaciones como $pronoun is "m")
    cuerpo = re.sub(r'(?<=_text_output to )(["`])([A-Za-z\']+)\1', rep, cuerpo)
    return re.sub(r'(?<=<<print )(["`])([A-Za-z\']+)\1(?=>>)', rep, cuerpo)

def pasaje_nuevo():
    """Código del pasaje de widgets nuevos (español)."""
    out = []
    mapa = {'lo': {'él': 'lo', 'ella': 'la', 'elle': 'le', 'ellos': 'los'}, 'o': {'él': 'o', 'ella': 'a', 'elle': 'e', 'ellos': 'os'},
            'un': {'él': 'un', 'ella': 'una', 'elle': 'une', 'ellos': 'unos'}, 'el': {'él': 'el', 'ella': 'la', 'elle': 'le', 'ellos': 'los'},
            'del': {'él': 'del', 'ella': 'de la', 'elle': 'de le', 'ellos': 'de los'}, 'al': {'él': 'al', 'ella': 'a la', 'elle': 'a le', 'ellos': 'a los'}}
    for pre, base in FAMILIAS.items():
        for k, tabla in mapa.items():
            js = '{' + ','.join(f'"{a}":"{b}"' for a, b in tabla.items()) + '}'
            for nom, cap in ((pre + k, False), (pre + k[0].upper() + k[1:], True)):
                if k == 'o' and cap: continue
                sal = f'(_es = {js}[_text_output.toLowerCase()] ?? "{list(tabla.values())[0]}")'
                if cap: sal = f'_es.charAt(0).toUpperCase() + _es.slice(1)'
                out.append(f'<<widget "{nom}">><<silently>><<{base} _args[0]>><<set {"_es = " + js + "[_text_output.toLowerCase()] ?? " + chr(34) + list(tabla.values())[0] + chr(34)}>><</silently>><<print {"_es" if not cap else "_es.charAt(0).toUpperCase() + _es.slice(1)"}>><</widget>>')
    # género del jugador para adjetivos que lo describen: "estás cansad<<po>>"
    out.append('<<widget "po">><<silently>><<set _g = ($player.gender is "f" or ($player.gender is "h" and $player.gender_appearance is "f")) ? "a" : "o">><</silently>><<print _g>><</widget>>')
    out.append('<<widget "pun">><<silently>><<set _g = ($player.gender is "f" or ($player.gender is "h" and $player.gender_appearance is "f")) ? "una" : "un">><</silently>><<print _g>><</widget>>')
    out.append('<<widget "pUn">><<silently>><<set _g = ($player.gender is "f" or ($player.gender is "h" and $player.gender_appearance is "f")) ? "Una" : "Un">><</silently>><<print _g>><</widget>>')
    out.append('<<widget "pbuen">><<silently>><<set _g = ($player.gender is "f" or ($player.gender is "h" and $player.gender_appearance is "f")) ? "buena" : "buen">><</silently>><<print _g>><</widget>>')
    out.append('<<widget "pel">><<silently>><<set _g = ($player.gender is "f" or ($player.gender is "h" and $player.gender_appearance is "f")) ? "la" : "el">><</silently>><<print _g>><</widget>>')
    return '\n'.join(out)

if __name__ == '__main__':
    print(aplicar_pronombres('He', '<<if $pronoun is "m">><<set _text_output to "He">><<elseif $pronoun is "f">><<set _text_output to "She">><</if>>'))
    print(aplicar_pronombres('bhis', '<<set _text_output to "its">> <<set _text_output to "her">>'))
    print(pasaje_nuevo()[:600])

# --- Personas genéricas: <<person>>, <<personsimple>>, <<persons>>, <<personssimple>> en español ---
PERSONA = {
    'person': '<<widget "person">><<silently>><<if $index is "tentacles">><<set $index to 0>><</if>><<set _text_output to setup.es.persona($description, $NPCList[$index].type, $npc_named, $role, $pronoun, $npcadult, _args[0])>><</silently>><<print _text_output>><</widget>>',
    'personsimple': '<<widget "personsimple">><<silently>><<set _text_output to setup.es.persona($description, $NPCList[$index].type, 0, $role, $pronoun, $npcadult, _args[0], true)>><</silently>><<print _text_output>><</widget>>',
    'persons': '<<widget "persons">><<silently>><<person _args[0]>><<set _text_output to ($npc_named is 1 ? "de " : (setup.es.femPersona($role, $pronoun) ? "de la " : "del ")) + _text_output>><</silently>><<print _text_output>><</widget>>',
    'personssimple': '<<widget "personssimple">><<silently>><<personsimple _args[0]>><<set _text_output to (setup.es.femPersona($role, $pronoun) ? "de la " : "del ") + _text_output>><</silently>><<print _text_output>><</widget>>',
}

def reemplazar_widget(codigo, nombre, nuevo):
    """Cambia el bloque <<widget "nombre">>...<</widget>> completo por 'nuevo'."""
    m = re.search(r'<<widget "' + re.escape(nombre) + r'"[^>]*>>.*?<</widget>>', codigo, re.S)
    if not m: return codigo, False
    return codigo[:m.start()] + nuevo + codigo[m.end():], True

def bloques_widget(codigo):
    """[(nombre, inicio, fin)] de cada <<widget>> del pasaje."""
    return [(m.group(1), m.start(), m.end()) for m in re.finditer(r'<<widget "(\w+)"[^>]*>>.*?<</widget>>', codigo, re.S)]

# --- Combate: nombres de enemigos en español (ver setup.es.elPersona / bestia / tipoEs en es_setup.js) ---
# <<He>> en la primera mención imprimía "The " + descripción ya traducida ("The mujer de cuerpo suave").
PERSONA['He'] = '''<<widget "He">><<silently>>
	<<if _args[0]>>
		<<if $NPCNameList.includes(_args[0])>>
			<<set $pronoun to C.npc[_args[0]].pronoun>>
		<<else>>
			<<if Number.isInteger(_args[0]) and between(_args[0],0,5)>>
				<<personselect _args[0]>>
			<</if>>
		<</if>>
	<</if>>
	<<if $NPCList[$index].intro is 1>>
		<<set $NPCList[$index].intro to 0>>
		<<if $npcrow.includes($index)>>
			<<if $npc.includes("Black Wolf") or $npc.includes("Great Hawk")>>
				<<set _text_output to setup.es.nombrado[$npc[$npcrow.indexOf($index)]] ?? $npc[$npcrow.indexOf($index)]>>
			<<elseif $npc.includes("Ivory Wraith")>>
				<<set _text_output to "la figura pálida">>
			<<elseif $NPCList[$index].name_known is 0>>
				<<set _text_output to setup.es.elPersona()>>
			<<else>>
				<<set _text_output to $npc[$npcrow.indexOf($index)]>>
			<</if>>
		<<else>>
			<<if $enemytype is "beast">>
				<<set _text_output to setup.es.art(setup.es.tipoEs($NPCList[$index].type))>>
			<<elseif $NPCList[$index].name_known is 1>>
				<<set _text_output to $NPCList[$index].name>>
			<<else>>
				<<set _text_output to setup.es.elPersona()>>
			<</if>>
		<</if>>
		<<set _text_output to _text_output.charAt(0).toUpperCase() + _text_output.slice(1)>>
	<<else>>
		<<if $pronoun>>
			<<he>><<capitalise>>
		<<else>>
			<<set _text_output to `<span class="red">[ERROR: undefined pronoun in "He"]</span>`>>
		<</if>>
	<</if>>
<</silently>>_text_output<</widget>>'''
# <<combatperson>>: "the slender man" -> "el hombre esbelto"; _text_output queda en español (solo lo leen
# combatpersons y combatPerson, que también imprimen español)
PERSONA['combatperson'] = '''<<widget "combatperson">><<silently>>
	<<if $npc_named is 1>>
		<<if $NPCList[$index].name_known is 1 and $description isnot "pale figure">>
			<<set _text_output to $NPCList[$index].fullDescription>>
		<<else>>
			<<set _text_output to setup.es.nombrado[$description] ?? setup.es.art($description, false, $pronoun is "f")>>
		<</if>>
	<<elseif $NPCList[$index].name_known is 1>>
		<<set _text_output to $NPCList[$index].name>>
	<<elseif $enemytype is "beast">>
		<<if $beastGroupFight is 1>>
			<<set _text_output to setup.es.art(setup.es.bestia($NPCList[$index].fullDescription))>>
		<<else>>
			<<set _text_output to setup.es.art(setup.es.tipoEs($NPCList[$index].type))>>
		<</if>>
	<<else>>
		<<set _text_output to setup.es.elPersona()>>
	<</if>>
<</silently>><<print _text_output>><</widget>>'''
PERSONA['combatpersons'] = '''<<widget "combatpersons">><<silently>><<combatperson>><<set _text_output to setup.es.de(_text_output)>><</silently>><<print _text_output>><</widget>>'''
# <<beasttype>> imprime el animal en español; _text_output sigue en inglés (beastsplural y otros lo comparan)
PERSONA['beasttype'] = '''<<widget "beasttype">><<silently>>
	<<if typeof _args[0] is "number">><<set _na to _args[0]>><<else>><<set _na to 0>><</if>>
	<<set _text_output to $NPCList[_na].type>>
<</silently>><<print setup.es.tipoEs(_text_output)>><</widget>>'''

# "revealing <<his>> moistened pussy" se armaba por pedazos en inglés: ahora lo arma setup.es.revelar (es_setup.js)
PERSONA['npcRevealText'] = '''<<widget "npcRevealText">><<silently>><<set _text_output to setup.es.revelar(_args[0], _args[1], _args[2], $enemyarousal)>><</silently>><<print _text_output>><</widget>>'''

# Pie de ropa de la barra lateral ("You are wearing a black hoodie...") en español: misma lógica, textos y orden españoles
PERSONA['pushClothingCaption'] = '''<<widget "pushClothingCaption">><<set _clothingCaptionItems.push(" " + setup.es.captionPrenda(_args[0]))>><</widget>>'''
PERSONA['clothingCaptionText'] = '''<<widget "clothingCaptionText">>
	<<run window.outfitChecks()>>
	<<if _fullyNaked is false>>
		<<set _clothingCaptionItems to []>>
		<<set _finally to ".">>
		<<set _text_output to "">>
		<<set _wearing to (_topless ? "<<possessedWord 'Vas'>> <span class='pink'>sin nada arriba</span> y llevas" : "<<possessedWord 'Llevas'>>")>>
		<<if !_overNaked>>
			<<clothingCaptionTextOver>>
		<</if>>
		<<if !_middleNaked>>
			<<clothingCaptionTextMiddle>>
		<</if>>
		<<clothingCaptionTextUnder>>
		<<set _text_output to _wearing>>
		<<if _clothingCaptionItems.length is 1>>
			<<set _text_output += (_nothingBut ? " nada más que" : " solo")>>
		<</if>>
		<<set _text_output += formatList(_clothingCaptionItems) + _finally>>
		<<print _text_output>>
		<<clothingCaptionTextGenitals>>
		<<if $worn.handheld.type.includes("rainproof")>>
			<br><br>
		<</if>>
		<<clothingCaptionTextHandheld>>
	<<elseif playerHasButtPlug()>>
		<<print "<<possessedWord 'Llevas'>> " + setup.es.unPrenda($worn.butt_plug.name) + ".">>
	<</if>>
	<<clothingCaptionTextNothing>>
	<<clothingCaptionTextMask>>
	<<if window.checkForExposedClothing()>>
		<br>
		<<clothingCaptionTextStrip>>
	<</if>>
	<<if isHermOrCrossdresser() or ($player.gender_appearance isnot $player.gender and $player.gender isnot "n")>>
		<br>
		<<clothingCaptionTextGender>>
	<</if>>
	<<if playerIsPregnant() and playerAwareTheyArePregnant() and playerBellySize() gt 7 or $bellySizeDebug>>
		<br>
		<<clothingCaptionTextPreggy>>
	<</if>>
	<<if $follower>>
		<<clothingCaptionTextFollower>>
	<</if>>
<</widget>>'''
PERSONA['clothingCaptionTextUnder'] = '''<<widget "clothingCaptionTextUnder">><<silently>>
	<<set $_exposed to (_overNaked and _middleNaked)>>
	<<if _underNaked>>
		<<if ($worn.over_upper.name isnot "naked" or $worn.upper.name isnot "naked") and ($worn.over_lower.name isnot "naked" or $worn.lower.name isnot "naked")>>
			<<set _finally to " <span class='purple'>sin nada debajo.</span>">>
		<<elseif $worn.over_upper.name is "naked" or $worn.over_lower.name is "naked" or $worn.upper.name is "naked" or $worn.lower.name is "naked">>
			<<set _finally to " <span class='purple'>y nada de ropa interior.</span>">>
		<</if>>
	<<else>>
		<<if $_exposed>>
			<<set _wearing to "<span class='pink'>" + (_topless ? "<<possessedWord 'Vas' 'pink'>> sin nada arriba y llevas" : "<<possessedWord 'Llevas' 'pink'>>")>>
			<<set _finally to ".</span>">>
		<</if>>
		<<if $worn.under_upper.name isnot "naked" and $worn.under_lower.name isnot "naked">>
			<<set _nothingBut to $_exposed and _underOutfit>>
			<<pushClothingCaption "under_upper">>
			<<if !_underOutfit>>
				<<pushClothingCaption "under_lower">>
			<</if>>
		<<elseif $worn.under_upper.name isnot "naked">>
			<<pushClothingCaption "under_upper">>
			<<set _nothingBut to $_exposed>>
			<<if !$_exposed and !_bottomless>>
				<<set _finally to ". <span class='purple'><<possessedWord 'No' 'purple'>> llevas " + ($player.gender_appearance isnot "m" ? "calzones" : "calzoncillos") + ".</span>">>
			<</if>>
		<<elseif $worn.under_lower.name isnot "naked">>
			<<pushClothingCaption "under_lower">>
			<<set _nothingBut to $_exposed>>
			<<if !$_exposed and !_topless and $player.breastsize gte 4 and ($player.sex isnot "m" or $backgroundTraits.includes("crossdresser"))>>
				<<set _finally to ". <span class='purple'><<possessedWord 'No' 'purple'>> llevas brasier.</span>">>
			<</if>>
		<</if>>
	<</if>>
<</silently>><</widget>>'''
PERSONA['clothingCaptionTextNothing'] = '''<<widget "clothingCaptionTextNothing">><<silently>>
	<<if _fullyNaked>>
		<<if $worn.genitals.name isnot "naked">>
			<<set $_text_output to "<<possessedWord 'Tu' 'red'>> " + setup.es.nomPrenda($worn.genitals.name) + " <<clothingCaptionChastityEffect>><<if playerChastity('anus')>> con escudo anal<</if>> no te da ningún consuelo.">>
		<<else>>
			<<set $_text_output to "<<possessedWord '¡Estás' 'red'>> completamente desnud<<po>>!">>
		<</if>>
	<<elseif _bottomless>>
		<<set $_text_output to "<<possessedWord '¡Tu' 'red'>> mitad inferior está completamente expuesta!">>
	<</if>>
<</silently>><<if $_text_output>><span class="red"><<print $_text_output>></span><</if>><</widget>>'''
PERSONA['clothingCaptionTextMask'] = '''<<widget "clothingCaptionTextMask">>
	<<if $worn.face.type.includes("mask")>>
		<br>
		<<possessedWord 'Tu'>> identidad está oculta tras <<print setup.es.tuPrenda($worn.face.name)>>.
	<</if>>
<</widget>>'''
PERSONA['clothingCaptionTextHandheld'] = '''<<widget "clothingCaptionTextHandheld">>
	<<silently>>
	<<if $worn.handheld.name isnot "naked" and !pcAreArmsBound("right") and !_prop>>
		<<set $_text_output to "<<possessedWord 'Llevas'>> " + setup.es.unPrenda($worn.handheld.name) + " en la mano.">>
	<</if>>
	<</silently>>
	<<if $_text_output>><<print $_text_output>><</if>>
<</widget>>'''
PERSONA['glans'] = '''<<widget "glans">><<silently>>
	<<if $penisuse is 0>>
		<<set _text_output to "glande">>
	<<else>>
		<<set _text_output to "tronco">>
	<</if>>
	<<if playerHasStrapon()>>
		<<set _text_output to "strap-on">>
	<</if>>
<</silently>><<print _text_output>><</widget>>'''
PERSONA['testicle'] = '''<<widget "testicle">><<silently>>
	<<if _args[0] is "clinical">>
		<<set $_pool to ["testículo"]>>
	<<else>>
		<<set $_pool to ["huevo", "testículo"]>>
	<</if>>
	<<set _text_output to $_pool.pluck()>>
<</silently>><<print _text_output>><</widget>>'''
PERSONA['testicles'] = '''<<widget "testicles">><<silently>>
	<<if _args[0] is "clinical">>
		<<set $_pool to ["testículos"]>>
	<<else>>
		<<set $_pool to ["huevos", "testículos", "testículos"]>>
	<</if>>
	<<set _text_output to $_pool.pluck()>>
<</silently>><<print _text_output>><</widget>>'''
# posesivo de un enemigo en combate: en inglés "Robin's"/"the man's" van ANTES del sustantivo; en español eso deja
# "De Robin vagina". Se imprime siempre "su" (armar convierte "la boca de <<their X>>" en "<<their X>> boca").
PERSONA['hisselect'] = '''<<widget "hisselect">><<silently>>
	<<set _n to _args[0]>>
	<<if $enemytype is "man" and $enemyno gte 2>>
		<<personselect _n>>
		<<if $NPCList[_n].intro is 1>><<set $NPCList[_n].intro to 0>><</if>>
		<<set _hisselect_output to `<<his>>`>>
	<<elseif $enemytype is "beast">>
		<<set _hisselect_output to `<<bhis>>`>>
	<<else>>
		<<set _hisselect_output to `<<his>>`>>
	<</if>>
<</silently>><<print _hisselect_output>><</widget>>'''
# sustantivos según la apariencia del jugador (en inglés imprimían "girl"/"boy"); el artículo lo corrige setup.es.articulos
def _gen(nom, m, f):
    return f'<<widget "{nom}">><<silently>>\n\t<<set _text_output to ($player.gender_appearance is "m" ? "{m}" : "{f}")>>\n<</silently>><<print _text_output>><</widget>>'
PERSONA['girl'] = _gen('girl', 'chico', 'chica')
PERSONA['girls'] = _gen('girls', 'chicos', 'chicas')
PERSONA['woman'] = _gen('woman', 'hombre', 'mujer')
PERSONA['women'] = _gen('women', 'hombres', 'mujeres')
PERSONA['lass'] = _gen('lass', 'muchacho', 'muchacha')
PERSONA['girlfriend'] = _gen('girlfriend', 'novio', 'novia')
PERSONA['lassie'] = '''<<widget "lassie">><<silently>>
	<<if C.npc.Doren.love gte 50>>
		<<set _text_output to ($player.gender_appearance is "m" ? "muchachito" : "muchachita")>>
	<<else>>
		<<set _text_output to ($player.gender_appearance is "m" ? "muchacho" : "muchacha")>>
	<</if>>
<</silently>><<print _text_output>><</widget>>'''
# lo mismo según el género del PNJ actual ($pronoun)
def _genN(nom, m, f):
    return f'<<widget "{nom}">><<silently>>\n\t<<set _text_output to ($pronoun is "m" ? "{m}" : "{f}")>>\n<</silently>><<print _text_output>><</widget>>'
PERSONA['girl_npc'] = _genN('girl_npc', 'chico', 'chica')
PERSONA['woman_npc'] = _genN('woman_npc', 'hombre', 'mujer')
PERSONA['women_npc'] = _genN('women_npc', 'hombres', 'mujeres')
PERSONA['lady_npc'] = _genN('lady_npc', 'hombre', 'dama')
PERSONA['gentleman_npc'] = _genN('gentleman_npc', 'caballero', 'dama')
PERSONA['sister_npc'] = _genN('sister_npc', 'hermano', 'hermana')
PERSONA['girlfriend_npc'] = _genN('girlfriend_npc', 'novio', 'novia')
PERSONA['wife_npc'] = _genN('wife_npc', 'esposo', 'esposa')

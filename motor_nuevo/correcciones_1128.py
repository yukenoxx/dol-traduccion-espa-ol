"""Correcciones 28/11 (capturas de pantalla del juego).
- "⁇" que Qwen dejó en lugar de < @ = y de comillas (armario roto, diálogos)
- "Ponerte la pijama": el mapa {..}[..] rompía el enlace [[...]]; ahora sin corchetes
- "Tu los brazos", "El baba en tu oído", "are drenched", "Punifícame", Bailey, etc."""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
M = Path(__file__).resolve().parent
G = {
 # armario (<<dynamic>>): Qwen cambió "<div @id=" por "⁇ div ⁇ id ⁇"
 '⁇ div ⁇ id ⁇ "Dynamic.bind(': '<div @id="Dynamic.bind(',
 # diálogos con "⁇" en vez de comillas
 '—¿Cómo qué? ⁇ preguntó.': '"¿Cómo qué?", preguntas.',
 '—¿Me lo han robado? ⁇ preguntó. "¡No deberías robar!"': '"¿E-es robado?", preguntas. "¡No deberías robar!"',
 '—¿Qué? ⁇ preguntó. ¿Asustado de lamerlo tú mismo?': '"¿Qué?", preguntas. "¿Te da miedo lamerlo tú?"',
 '—¿Qué hay de ti? ⁇ preguntó ella.': '"¿Y tú?", pregunta ella.',
 '—¿Por qué me mirabas? ⁇ preguntas.': '"¿Por qué me mirabas?", preguntas.',
 '—¿Qué vas a hacer? ⁇ interrumpió. ¿Me entregas a la policía? Les contaré': '"¿Que vas a qué?", interrumpes. "¿Entregarme a la policía? Les contaré',
 'No estás cometiendo suicidio social. Estás mintiendo."': 'No vas a cometer un suicidio social. Estás fanfarroneando."',
 '—¿Estás segur<<po>> de que vas a decir que no...? ⁇ les sonríes dulcemente. "Tal vez podría ... ofrecer algo también ..."':
   '"¿S-seguro que vas a decir que no...?" Les sonríes con dulzura. "Tal vez yo podría... ofrecer algo también..."',
 '<<He>> te agarra por un tiempo. Pones una mano en <<his>> cabeza. —¿Estás bien? ⁇ preguntó.':
   '<<He>> te abraza un rato. Le pones una mano en la cabeza. "¿Estás bien?", preguntas.',
 'Te pones de pie y tiras de Robin para <<his>> pies. —¿Estás bien? ⁇ preguntó.': 'Te pones de pie y ayudas a Robin a levantarse. "¿Estás bien?", preguntas.',
 '—¿No lo estás? ⁇ preguntó.': '"¿No?", preguntas.',
 '—¿Estás bien? ⁇ preguntó.': '"¿E-estás bien?", preguntas.',
 # "Ponerte la pijama": sin {..}[..] dentro del enlace [[...]]
 '"Ponerte " + ({"Pyjamas": "la pijama", "Swimwear": "el traje de baño", "School uniform": "el uniforme escolar"}[_outfitname] || _outfitname) + " y meterte a la cama"':
   '"Ponerte " + (_outfitname is "Pyjamas" ? "la pijama" : _outfitname is "Swimwear" ? "el traje de baño" : _outfitname is "School uniform" ? "el uniforme escolar" : _outfitname) + " y meterte a la cama"',
 # artículo doble tras possessedWord ("Tu los brazos"): la palabra que imprime ya es la española
 "<<possessedWord 'Your' 'pink'>> los ": "<<possessedWord 'Tus' 'pink'>> ",
 "<<possessedWord 'Your' 'pink'>> las ": "<<possessedWord 'Tus' 'pink'>> ",
 "<<possessedWord 'Your' 'purple'>> el ": "<<possessedWord 'Tu' 'purple'>> ",
 "<<possessedWord 'Your' $_textCol>> la ": "<<possessedWord 'Tu' $_textCol>> ",
 "<<possessedWord 'Your' 'gold'>> tu ": "<<possessedWord 'Tu' 'gold'>> ",
 "<<possessedWord 'Your' 'red'>> tu ": "<<possessedWord 'Tu' 'red'>> ",
 "<<possessedWord 'your' 'pink'>> tus ": "<<possessedWord 'tus' 'pink'>> ",
 # baba del oído
 "El $parasite.left_ear.name en <<possessedWord 'your' 'lewd'>> oído izquierdo influye <<possessedWord 'your' 'lewd'>> pensamientos":
   "La baba de <<possessedWord 'tu' 'lewd'>> oído izquierdo influye en <<possessedWord 'tus' 'lewd'>> pensamientos",
 "El $parasite.right_ear.name en <<possessedWord 'your' 'lewd'>> oído derecho influye <<possessedWord 'your' 'lewd'>> pensamientos":
   "La baba de <<possessedWord 'tu' 'lewd'>> oído derecho influye en <<possessedWord 'tus' 'lewd'>> pensamientos",
 "Los $parasite.left_ear.name en cada oído influyen <<possessedWord 'your' 'lewd'>> pensamientos":
   "La baba de cada oído influye en <<possessedWord 'tus' 'lewd'>> pensamientos",
 ' mientras el baba en tu oreja ': ' mientras la baba de tu oído ',
 ' como el fango en tu oído no lo permitió.': ' porque la baba de tu oído no lo permitió.',
 'El baba de la oreja se niega': 'La baba de tu oído se niega',
 # ropa mojada/movida en el panel ("Tus pantalones y bóxers are drenched")
 '<<set $_verb to ($_verbIsPlural ? " are drenched, " : " is drenched, ")>>': '<<set $_verb to ($_verbIsPlural ? " chorrean, " : " chorrea, ")>>',
 '<<set $_verb to ($_verbIsPlural ? " have been pulled aside, " : "ha sido apartado,")>>': '<<set $_verb to ($_verbIsPlural ? " se han hecho a un lado, " : " se ha hecho a un lado, ")>>',
 '<<set $_verb to ($_verbIsPlural ? " have been pulled up, " : "ha sido levantado,")>>': '<<set $_verb to ($_verbIsPlural ? " se han subido, " : " se ha subido, ")>>',
 '<<set $_verb to ($_verbIsPlural ? " have been pulled down, " : "ha sido bajado,")>>': '<<set $_verb to ($_verbIsPlural ? " se han bajado, " : " se ha bajado, ")>>',
 '<<set $_verb to ($_verbIsPlural ? " have been pulled to the side, " : "ha sido tirado hacia un lado,")>>': '<<set $_verb to ($_verbIsPlural ? " se han corrido hacia un lado, " : " se ha corrido hacia un lado, ")>>',
 '<<set _output += " and <<possessedWord \'your\'>> ">>': '<<set _output += " y <<possessedWord \'tu\'>> ">>',
 # Bailey y sus matones
 '"Punifícame como quieras, pero deja a <<nnpc_he "Robin">> fuera de esto."': '"Castígame como quieras, pero a Robin déjal<<nnpc_o "Robin">> fuera de esto."',
 'El <<personselect $enemynomax>><<person>> asiente y agarra a Robin,': '<<personselect $enemynomax>><<El>> <<person>> asiente y agarra a Robin,',
 'Los <<personselect $enemynomax>><<person>> asiente y agarra a Robin, mientras Bailey regresa <<person1>>la mirada hacia ti.':
   '<<personselect $enemynomax>><<El>> <<person>> asiente y agarra a Robin, mientras Bailey <<person1>>vuelve la mirada hacia ti.',
 'mientras Bailey regresa la mirada de <<person1>> hacia ti.': '<<person1>>mientras Bailey vuelve la mirada hacia ti.',
 '<<He>> rasca el lado de tu cara.': '<<He>> te araña la mejilla.',
 '<<He>> golpea tu nariz.': '<<He>> te golpea la nariz.',
 # enlaces
 '[[Ofrecerte a ti mismo|': '[[Ofrecerte|',
 # Bailey en combate: prefijo de lo que dice ("Ella hisses.")
 '"<<He>> mocks. "': '"<<He>> se burla. "', '"<<He>> hisses. "': '"<<He>> sisea. "', '"<<He>> snarls. "': '"<<He>> gruñe. "',
 '"<<He>> moans. \\': '"<<He>> gime. \\', '"<<He>> growls"': '"<<He>> gruñe"', '"<<He>> grunts"': '"<<He>> gruñe"',
 '"<<He>> hisses"': '"<<He>> sisea"', '"<<He>> purrs"': '"<<He>> ronronea"', '"<<He>> snarls"': '"<<He>> gruñe"', '"<<He>> whispers"': '"<<He>> susurra"',
}
F = json.load(open(M / 'finales_es.json', encoding='utf-8'))
F.setdefault('*', {}).update(G)
json.dump(F, open(M / 'finales_es.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('globales:', len(F['*']))

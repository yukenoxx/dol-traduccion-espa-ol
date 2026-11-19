"""Segunda tanda de combate (bot 17/11 noche, 2.ª medición). Agrega a finales_es.json["*"] (último paso del armado)."""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
M = Path(__file__).resolve().parent
PARTES = ('({back:"espalda", forehead:"frente", left_cheek:"mejilla izquierda", right_cheek:"mejilla derecha", '
          'left_shoulder:"hombro izquierdo", right_shoulder:"hombro derecho", left_thigh:"muslo izquierdo", '
          'right_thigh:"muslo derecho", pubic:"zona pubiana", left_bottom:"nalga izquierda", right_bottom:"nalga derecha", '
          'leftarm:"brazo izquierdo", rightarm:"brazo derecho", vaginaoutside:"labios", thigh:"muslos"}[_args[0]] ?? _args[0].replace(/_/g," "))')
T = {
    # widget bodypart: salía en inglés ("back") y el respaldo lo traducía suelto ("tu atrás")
    '<<set _text_output to "pubic area">>': '<<set _text_output to "zona pubiana">>',
    '<<set _text_output to "left ass cheek">>': '<<set _text_output to "nalga izquierda">>',
    '<<set _text_output to "right ass cheek">>': '<<set _text_output to "nalga derecha">>',
    '<<set _text_output to "left arm">>': '<<set _text_output to "brazo izquierdo">>',
    '<<set _text_output to "right arm">>': '<<set _text_output to "brazo derecho">>',
    '<<set _text_output to "labia">>': '<<set _text_output to "labios vaginales">>',
    '<<set _text_output to "thighs">>': '<<set _text_output to "muslos">>',
    '\t\t\t<<set _text_output to _args[0].replace(/_/g," ")>>\n\t<</switch>>\n\t<<print _text_output>>':
        '\t\t\t<<set _text_output to ' + PARTES + '>>\n\t<</switch>>\n\t<<print _text_output>>',
    # "Del hombre vagina presiona..." -> "Su vagina presiona..."
    '><<combatPersons>> <<npc': '>Su <<npc',
    '<<personselect $_npcA>><<combatPersons>> <<npc': '<<personselect $_npcA>>Su <<npc',
    '<<personselect $_npcB>><<combatpersons>> <<npc': '<<personselect $_npcB>>su <<npc',
    'uniéndose <<personselect _npcB>><<combatPersons>> <<npcPenisSimple _npcB>><<personselect _npcA>>': 'uniéndose al <<personselect _npcB>><<npcPenisSimple _npcB>> <<combatpersons>><<personselect _npcA>>',
    'Sientes la mano de <<combatpersons>>': 'Sientes la mano <<combatpersons>>',
    # partes del enemigo: "quim" y "pussy" los traducía el respaldo ("químico")
    'either("vagina","vagina","quim","pussy")': 'either("vagina","vagina","vulva","vagina")',
    # agarrar (en Latinoamérica "coger" no sirve aquí)
    '<<He>> coge y <<strokes>>': '<<He>> agarra y <<strokes>>',
    '<<He>> acaricia y <<strokes>>': '<<He>> manosea y <<strokes>>',
    '<<print either("coge","azota","empuja")>> su culo': '<<print either("aprieta","azota","empuja")>> su culo',
    # juguetes
    'either("frotta","golpea")': 'either("frota","golpea")',
    'either("golpea","tapa","burla","frote")': 'either("golpea","da golpecitos en","frota","frota")',
    'either("rubs","frots","fences")': 'either("frota","restriega","frota")',
    'en la mano izquierda de su _args[0] hand': 'en su mano _args[0]',
    'en la mano de su _args[0]': 'en su mano _args[0]',
    # escritura en el cuerpo
    '<<He>> lee el "<<print $skin[_args[0]].writing>>" escrito en tu <<bodypart _args[0]>>.': '<<He>> lee lo que tienes escrito en tu <<bodypart _args[0]>>: "<<print $skin[_args[0]].writing>>".',
    '<<He>> se queda pensativo mientras <<he>> desliza el <<print $NPCList[_n].lefttool>> sobre tu': '<<He>> se queda pensando mientras pasa su <<print $NPCList[_n].lefttool>> por tu',
    '<<He>> se queda pensando mientras <<he>> desliza el <<print $NPCList[_n].righttool>> sobre tu': '<<He>> se queda pensando mientras pasa su <<print $NPCList[_n].righttool>> por tu',
    '<<He>> se queda pensativo mientras <span class="lblue"><<he>>': '<<He>> se queda pensando mientras <span class="lblue">',
    '<<He>> se queda pensando mientras <span class="lblue"><<he>>': '<<He>> se queda pensando mientras <span class="lblue">',
    # sueltas
    '"No te desobedezcas."': '"No me desobedezcas."',
    'Te doblas los dedos de los pies, dejando que el orgasmo te lleve.': 'Encoges los dedos de los pies y te dejas llevar por el orgasmo.',
    'Tratas de mantener <<hisselect $feettarget>> vulva lejos con los pies, pero <<he>> se la aleja.': 'Tratas de mantener su vulva lejos con los pies, pero <<he>> te aparta los pies.',
    'Cavas tus uñas en la mano de <<him>> alrededor de tu garganta y tiras de ella.': 'Le clavas las uñas en la mano que te aprieta la garganta y tiras de ella.',
    'apoya <<print ($player.breastsize is 0 ?"against":"between")>> tu <<breasts>>': 'se apoya <<print ($player.breastsize is 0 ?"contra":"entre")>> tus <<breasts>>',
}
F = json.load(open(M / 'finales_es.json', encoding='utf-8'))
F.setdefault('*', {}).update(T)
json.dump(F, open(M / 'finales_es.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('globales:', len(F['*']))

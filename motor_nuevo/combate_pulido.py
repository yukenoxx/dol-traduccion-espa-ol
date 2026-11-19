"""Correcciones de frases de combate que salieron raras o rotas en el bot de combate (17/11 noche).
Se guardan en finales_es.json bajo la clave "*" (se aplican a todos los pasajes, como último paso del armado).
Cada clave es el texto EXACTO del armado actual; el valor, el español corregido. Correr y luego armar."""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
M = Path(__file__).resolve().parent
T = {
    # dedos que se demoran
    'sus dedos lingering alrededor de tu': 'dejando que sus dedos se entretengan en tu',
    # empujes: palabras sueltas que se insertan en "<<He>> embiste ... X su pene contra..."
    '\tsmashing\n': '\testrellando\n',
    '<</if>> smashing su': '<</if>> estrellando su',
    '\tcercado\n': '\tembistiendo\n',
    # nalgadas: "chapa", "tapa" y "patea" no significan azotar
    'either("golpea","chapa","tapa","patea","golpea")': 'either("golpea","azota","azota","pega","golpea")',
    # lubricante
    '<<He>> desecha el lubricante en la mano de su _args[0].': '<<He>> se echa lubricante en la mano _args[0].',
    # fallar la penetración ("fallass ... arrójala")
    'pero fallas<<if !$npcSub>>s<</if>> para penetrar,</span> en vez de eso, arrójala y frótala entre tus nalgas.':
        'pero <<if $npcSub>>no logras<<else>>no logra<</if>> penetrar,</span> y en su lugar <<if $npcSub>>lo frotas<<else>>lo frota<</if>> entre tus nalgas.',
    'la punta presiona en ti, un empuje lejos de penetrar.': 'la punta presiona contra ti, a un empujón de penetrarte.',
    # dolor
    'Proteges las partes sensibles de tu cuerpo, protegiéndolas de más daño.': 'Cubres las partes sensibles de tu cuerpo para protegerlas de más daño.',
    'Una parte de ti saborea el dolor en el que estás': 'Una parte de ti saborea el dolor, y',
    ' te reúnes.': ' te recompones.',
    # muslo
    '<<He>> frota contra tu muslo mientras lo aprieta con el suyo propio.': '<<He>> se frota contra tu muslo mientras lo aprieta entre los suyos.',
    # habla del enemigo: concordancia con el jugador
    '"Tus <<breasts>> son tan lindas."': '"Me encantan tus <<breasts>>."',
    '"Eres tan guapa <<girl>>."': '"Eres guapísim<<po>>."',
    '"Eres tan linda <<girl>>."': '"Eres tan lind<<po>>."',
    'una buena <<girl>>': '<<pun>> <<pbuen>> <<girl>>',
    'Una buena <<girl>>': '<<pUn>> <<pbuen>> <<girl>>',
    'buena <<girl>>': '<<pbuen>> <<girl>>',
    'linda <<girl>>': 'lind<<po>> <<girl>>',
    '"Fuiste hecho para esto."': '"Naciste para esto."',
    '<<He>> está perdido en el momento.': '<<He>> está fuera de sí.',
    # cogida con más fuerza
    '<<He>> te coge a tu <<bottom>>': '<<He>> te coge el <<bottom>>',
    'Sientes <<him>> acercándose su pico y monta <<him>>': 'Sientes que está a punto de venirse y l<<o>> montas',
    'Sientes <<him>> acercándose al pico y montas a <<him>>': 'Sientes que está a punto de venirse y l<<o>> montas',
    # cuello
    'te mantiene abajo <<if _hands is 2>>con ambas manos alrededor<<else>>del<</if>> tu cuello.':
        'te inmoviliza <<if _hands is 2>>con ambas manos alrededor de tu cuello<<else>>por el cuello<</if>>.',
    # rotulador
    '<<He>> saca <span class="pink">permanente</span> rotulador de su bolsillo': '<<He>> saca un rotulador <span class="pink">permanente</span> de su bolsillo',
    # pezón
    '<<He>> te chupa tu <<nipple>> mientras su lengua trabaja la punta.': '<<He>> te chupa el <<nipple>> mientras le pasa la lengua por la punta.',
    'te chupa tu <<penis>>': 'te chupa el <<penis>>',
    # cantidades de lubricante (los widgets *_lube_amount se leen detrás de "Ayudado por")
    '<span class="red">copioso</span> importes': 'cantidades <span class="red">copiosas</span>',
    '<span class="pink">amplia</span> importes': 'cantidades <span class="pink">abundantes</span>',
    '<span class="pink">gran cantidad</span>': 'una <span class="pink">gran cantidad</span>',
    '<span class="purple">justo</span> cantidad': 'una cantidad <span class="purple">razonable</span>',
    '<span class="purple">escaso</span> cantidad': 'una cantidad <span class="purple">escasa</span>',
    '<span class="purple">miserable</span> cantidad': 'una cantidad <span class="purple">miserable</span>',
}
F = json.load(open(M / 'finales_es.json', encoding='utf-8')) if (M / 'finales_es.json').exists() else {}
F.setdefault('*', {}).update(T)
json.dump(F, open(M / 'finales_es.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('globales:', len(F['*']))

"""Octava tanda de combate (18/11): resto de Widgets Actions Text."""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
M = Path(__file__).resolve().parent
G = {
 '"Podría estar expuesto, ¡pero no tengo miedo de ti!"': '"Podré estar expuest<<po>>, ¡pero no te tengo miedo!"',
 'intentar verme desnuda."': 'intentar verme desnud<<po>>."',
 'la última persona que me vio desnuda, ¿sabes?"': 'la última persona que me vio desnud<<po>>, ¿sabes?"',
 'no has pagado para verme desnuda.': 'no has pagado para verme desnud<<po>>.',
 '"Es tu culpa que me sienta raro.': '"Es tu culpa que me sienta rar<<po>>.',
 'Abres la boca para regañar a <<him>> de nuevo,': 'Abres la boca para regañarl<<o>> de nuevo,',
 '"varía tus movimientos hacia arriba y abajo contra su cock,"': '"varías tus movimientos de arriba abajo contra su verga,"',
 '<<vaginaltext>> tes frota contra': '<<vaginaltext>> te frotas contra',
 'Impulsado por el instinto': 'Impulsad<<po>> por el instinto',
 'Impulsado en parte por el instinto': 'Impulsad<<po>> en parte por el instinto',
 'tú <<vaginaltext>> frota': '<<vaginaltext>> frotas',
 'tú <<peniletext>> frota': '<<peniletext>> frotas',
 'tú <<analtext>> frota': '<<analtext>> frotas',
 'tú <<peniletext>> empuja hacia': '<<peniletext>> empujas hacia',
 '"clench your thighs over <<his>> pussy,"': '"aprietas los muslos sobre su vagina,"',
 '"teje tu <<pussy>> alejándola en el ápice de cada embestida,"': '"apartas tu <<pussy>> en el punto más alto de cada embestida,"',
 'Tu <<penis>> es tragada y regurgitada rítmicamente por': 'Tu <<penis>> entra y sale rítmicamente de',
 'Tu <<penis>> es tragado y regurgitado rítmicamente por': 'Tu <<penis>> entra y sale rítmicamente de',
 'Tu <<penis>> es engullido y regurgitado rítmicamente por': 'Tu <<penis>> entra y sale rítmicamente de',
 'mientras él apoya contra ella.': 'mientras embiste contra ella.',
 'mientras él se abalanza furiosamente contra ella.': 'mientras se abalanza furiosamente contra ella.',
 'Movés la pelvis, mueves tu <<pussy>> lejos del': 'Mueves la pelvis y apartas tu <<pussy>> del',
 'Movés la pelvis, apartas': 'Mueves la pelvis y apartas',
 'de la de la bestia': 'de la bestia',
 '"D-don\'t hurt me," dices.': '"N-no me lastimes", dices.',
}
F = json.load(open(M / 'finales_es.json', encoding='utf-8'))
F.setdefault('*', {}).update(G)
json.dump(F, open(M / 'finales_es.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('globales:', len(F['*']))

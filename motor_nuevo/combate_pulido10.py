"""Décima tanda de combate (18/11): lo que salió en el bot de combate de 380 turnos."""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
M = Path(__file__).resolve().parent
G = {
 '<<He>> parece molestado por tu ataque.': '<<He>> parece molest<<o>> por tu ataque.',
 'Tu boca está envuelta por <<combatpersons>>.': 'La boca <<combatpersons>> envuelve la tuya.',
 'Están a punto de presionar tu boca con <<combatpersons>>.': 'La boca <<combatpersons>> está a punto de pegarse a la tuya.',
 '<span class="purple">La mano de <<him>> permanece en tu garganta.</span>': '<span class="purple">Su mano sigue en tu garganta.</span>',
 '<span class="blue">y desecha <<print $NPCList[_n].lefttool>> por frustración.</span>': '<span class="blue">y, frustrad<<o>>, suelta <<print $NPCList[_n].lefttool>>.</span>',
 '<span class="blue">y desecha <<print $NPCList[_n].righttool>> por frustración.</span>': '<span class="blue">y, frustrad<<o>>, suelta <<print $NPCList[_n].righttool>>.</span>',
 ' te coge a tu ': ' coge tu ',
 '<<He>> se mueve lentamente su culo contra tus labios.': '<<He>> mueve lentamente su culo contra tus labios.',
 '<<He>> te muerde tus pezones.': '<<He>> te muerde los pezones.',
 'se filtra del <<hisselect _n>>.': 'se filtra de su pezón.',
 'Te sientes más confiada': 'Te sientes más confiad<<po>>',
 'Te sientes más confiado': 'Te sientes más confiad<<po>>',
 'Te sientes más segura': 'Te sientes más segur<<po>>',
 'Te sientes más seguro': 'Te sientes más segur<<po>>',
 # "Tu cabeza está presionada contra su gotea pecho enorme" / "contra la de la mujer menuda pecho grande"
 'contra\n\t\t<<if $enemyno gte 2>>\n\t\t\tla <<persons>>\n\t\t<<else>>\n\t\t\tsu\n\t\t<</if>>\n\t\t<<if $NPCList[_j].lactation is 1 and $settings.breastFeedingEnabled>>\n\t\t\tgotea\n\t\t<</if>>\n\t\t<<print setup.es.desc($NPCList[_j].breastdesc)>>.':
   'contra\n\t\t<<if $enemyno gte 2>>\n\t\t\tel <<print setup.es.desc($NPCList[_j].breastdesc)>> <<persons>>\n\t\t<<else>>\n\t\t\tsu <<print setup.es.desc($NPCList[_j].breastdesc)>>\n\t\t<</if>><<if $NPCList[_j].lactation is 1 and $settings.breastFeedingEnabled>>, que gotea<</if>>.',
}
for en, es in [('Very Easy', 'Muy fácil'), ('Easy', 'Fácil'), ('Medium', 'Normal'), ('Very Hard', 'Muy difícil'), ('Hard', 'Difícil'), ('Very Difficult', 'Muy difícil'), ('Difficult', 'Difícil')]:
    G["'(" + en + ")'"] = "'(" + es + ")'"
    G['>(' + en + ')<'] = '>(' + es + ')<'
F = json.load(open(M / 'finales_es.json', encoding='utf-8'))
F.setdefault('*', {}).update(G)
json.dump(F, open(M / 'finales_es.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('globales:', len(F['*']))

"""Cuarta tanda (18/11): acciones del jugador al cubrirse ("tú cubre tu culo con tus mano") y "de de la mujer"."""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
M = Path(__file__).resolve().parent
MANOS = '<<print setup.es.manos($_hands)>>'
GEN = '<<print setup.es.genital($_genital)>>'

# Widgets Effects Hands: "You <resist...> and cover your X with your left hand."
P = {
    '\n\t\ttú\n\t\t<<if $hypnosis_traits.cover gte 1>>\n\t\t\t<span class="green">resiste los pensamientos intrusivos</span> y\n\t\t<</if>>':
        '\n\t\t<<if $hypnosis_traits.cover gte 1>>\n\t\t\t<span class="green">Resistes los pensamientos intrusivos</span> y cubres\n\t\t<<else>>\n\t\t\tCubres\n\t\t<</if>>',
    'cubre tu <<print $_genital>> con tu <<print $_hands>>, tirando de la toalla más sobre ella.':
        'tu ' + GEN + ' con ' + MANOS + ' y estiras la toalla para taparte más.',
    'cubre tu <<print $_genital>> con tu <<print $_hands>>.': 'tu ' + GEN + ' con ' + MANOS + '.',
    'cubre tu culo con tus <<print $_hands>>, tirando de la toalla más sobre ella.':
        'tu culo con ' + MANOS + ' y estiras la toalla para taparte más.',
    'cubre tu culo con tus <<print $_hands>>.': 'tu culo con ' + MANOS + '.',
    'Te acaricias la vulva, separándola con tu <<print $_hands>>.': 'Te acaricias la vulva y la separas con ' + MANOS + '.',
    'Te acaricias la vulva con tu <<print $_hands>>, señalándola.': 'Te acaricias la vulva con ' + MANOS + ', exhibiéndola.',
    'Te burlas suavemente de tu vulva, extendiéndola con tu <<print $_hands>>.': 'Juegas suavemente con tu vulva y la abres con ' + MANOS + '.',
    'acaricias suavemente tu vulva con tu <<print $_hands>>, señalándola.': 'acaricias suavemente tu vulva con ' + MANOS + ', exhibiéndola.',
    'Estás a tientas tu <<bottom>>, separando las mejillas con ambas manos.': 'Te manoseas el trasero y separas las nalgas con ambas manos.',
    'Estás a tientas tu <<bottom>> con tus <<print $_hands>>, dándole pequeñas bofetadas.': 'Te manoseas el trasero con ' + MANOS + ' y te das pequeñas nalgadas.',
    'Estás a tientas tu <<bottom>> con tus <<print $_hands>>, dándole una pequeña bofetada.': 'Te manoseas el trasero con ' + MANOS + ' y te das una pequeña nalgada.',
}
# <<combatpersons>> ya devuelve "de la mujer" / "del hombre"
G = {
    ' de <<combatpersons>>': ' <<combatpersons>>',
    ' a <<combatpersons>>': ' a <<combatperson>>',
    # doble penetración: "..., junto al otro pene" (el texto lleva el artículo)
    '["alongside","alongside","in time with","heedless of","pounding away against","thrusting against"]':
        '["junto al","junto al","al ritmo del","sin importarle el","chocando contra el","embistiendo contra el"]',
    '["alongside","alongside","in time with","heedless of","pounding against","thrusting against"]':
        '["junto al","junto al","al ritmo del","sin importarle el","chocando contra el","embistiendo contra el"]',
    '$_alongsidetext el otro pene': '$_alongsidetext otro pene',
}
# Widgets Effects Man: "You <resist...> and cover your face with your left hand."
T4 = '\n\t\t\t\t'
PM = {T4 + 'tú' + T4 + '<<if $hypnosis_traits.cover gte 1>>' + T4 + '\t<span class="green">resiste los pensamientos intrusivos</span> y' + T4 + '<</if>>' + T4 + 'Cubre tu cara con ' + x + '.':
      T4 + '<<if $hypnosis_traits.cover gte 1>>' + T4 + '\t<span class="green">Resistes los pensamientos intrusivos</span> y te cubres' + T4 + '<<else>>' + T4 + '\tTe cubres' + T4 + '<</if>>' + T4 + 'la cara con ' + x + '.'
      for x in ('las manos', 'la mano izquierda', 'la mano derecha')}
F = json.load(open(M / 'finales_es.json', encoding='utf-8'))
F.setdefault('Widgets Effects Man', {}).update(PM)
F.setdefault('Widgets Effects Hands', {}).update(P)
F.setdefault('*', {}).update(G)
json.dump(F, open(M / 'finales_es.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Effects Hands:', len(F['Widgets Effects Hands']), 'globales:', len(F['*']))

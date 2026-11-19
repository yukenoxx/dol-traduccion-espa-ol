"""Arreglos puntuales de las capturas del usuario (partida de prueba, 2026-11-09). Van a pasaje_literales.json."""
import json, re, html, sys
sys.stdout.reconfigure(encoding='utf-8')

A = {
 'Robin Watch': {
  'y miras a <<him>> jugar.': 'y <<lo>> miras jugar.',
  'Chateas con <<him>>.': 'Platicas con <<him>>.',
  'y <<hes>> capaz de mantener': 'y es capaz de mantener',
  'Intentas chatear con <<him>>, pero <<hes>> tan absorto en el juego que <<he>> no puede apartar la mirada.':
  'Intentas platicar con <<him>>, pero está tan absort<<o>> en el juego que no puede apartar la mirada.',
 },
 'Widgets speech-Robin': {
  '`"Would you say mine\'s your favourite?" <<He>> smiles.`': '`"¿Dirías que la mía es tu favorita?" <<He>> sonríe.`',
  '`"Don\'t make me wait any longer," <<he>> says.`': '`"No me hagas esperar más", dice.`',
  '`"I\'d like to have you inside me," <<he>> smiles, the blush in sus cheeks deepening.`':
  '`"Me gustaría tenerte dentro de mí", sonríe, con el rubor de sus mejillas cada vez más intenso.`',
  '"Hoy eres muy cariñoso/a." <<He>> <<= either("giggles","chuckles","smiles")>>.':
  '"Hoy estás muy cariños<<po>>." <<He>> <<= either("suelta una risita","se ríe","sonríe")>>.',
 },
 'Hallways Delinquent Lockers 2': {
  '"Parece que la <<girl>> está intentando ser un héroe."': '"Parece que <<pel>> chic<<po>> quiere jugar a ser héroe."',
  '"¿Por qué no le enseñamos a este goodie two-shoes <span class="red">una lección</span> sobre cómo <<pshe>> debería estar tratando <<pher>> mejor?"':
  '"¿Por qué no le damos <<pal>> santit<<po>> <span class="red">una lección</span> sobre cómo debería tratar a sus superiores?"',
 },
 'Canteen Lunch Robin': {'[[Tease debajo de la mesa|': '[[Provocar debajo de la mesa|'},
 'Prison Yard Speak': {'<<He>> estaba tan absorto que <<he>> no te notó': 'Estaba tan absort<<o>> que no te notó'},
 'Whitney Trick Refuse': {'está tan absorto <<he>> no se da cuenta.': 'está tan absort<<o>> que no se da cuenta.'},
 'Flats Hookah Work Window Stare': {'Estás tan absorto que': 'Estás tan absort<<po>> que'},
}

if __name__ == '__main__':
    t = open(r'D:\traduccion degress of lewdity\extraido\JUEGO\DoLPlus\_motor_nuevo.html', encoding='utf-8').read()
    N = {html.unescape(m.group(1)): html.unescape(m.group(2)) for m in re.finditer(r'<tw-passagedata[^>]*name="([^"]*)"[^>]*>(.*?)</tw-passagedata>', t, re.S)}
    p = r'D:\traduccion degress of lewdity\motor_nuevo\pasaje_literales.json'
    j = json.load(open(p, encoding='utf-8'))
    for pas, d in A.items():
        for a, b in d.items():
            if a not in N.get(pas, ''): print('NO ESTÁ:', pas, '|', a[:80])
            j.setdefault(pas, {})[a] = b
    json.dump(j, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('ok')

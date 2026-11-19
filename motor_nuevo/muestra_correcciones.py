"""Correcciones a mano de las líneas 'mal' de la muestra de calidad del 17/11 (semilla 7, 100 líneas).
Se buscan por el comienzo del inglés y se corrige salida/lineas_es.json (se guarda copia .bak la primera vez)."""
import json, sys, shutil
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
M = Path(__file__).resolve().parent; P = M / 'salida' / 'lineas_es.json'
if not (M / 'salida' / 'lineas_es.json.bak_muestra').exists(): shutil.copy(P, M / 'salida' / 'lineas_es.json.bak_muestra')
d = json.load(open(P, encoding='utf-8'))
C = {  # inicio del inglés -> (texto viejo, texto nuevo) reemplazos dentro de la traducción
 '"But <<person2>><<he>> might think': [('no le gustas a <<lo>>', 'no te gusta')],
 'scowls and takes your glass.': [('te llevas tu vaso. "Vale.', 'te quita el vaso. "Está bien.')],
 'Mouths suck and massage milk': [('Bosas chupan', 'Unas bocas chupan')],
 'You follow <<his>> instruction and pull down your $worn.under_lower.name while': [('mientras él tiene la espalda vuelta', 'mientras te da la espalda')],
 '"You can buy a new shirt here." <<He>> keeps working': [('Él sigue trabajando', '<<He>> sigue trabajando')],
 'Sydney removes <<person6>><<his>> glasses': [('Sydney quita las gafas de <<person6>>, entregándolas junto con su ropa.', '<<person6>>Sydney se quita los lentes y los entrega junto con su ropa.')],
 "Avery's hand twitches up like": [('En cambio, <<He>> apoya', 'En cambio, apoya'), ('señala con sus manos entrelazadas en posición de estuche frente a ti', 'junta las yemas de los dedos apuntando hacia ti')],
 '"Smile for the camera. Show how much you like this <<print either(': [('Sonríe por la cámara. Muestra cuánto te gusta esto, <<print either("ass", "ass", "butt")>>.', '"Sonríe para la cámara. Muestra cuánto te gusta esto en el <<print either("culo", "culo", "trasero")>>."')],
 'You hear a siren, and look over your shoulder.': [('"¿Les damos la vuelta?"', '"¿Los perdemos?"')],
 'Sirris looks at you while you stand there.': [('"¿Qué estás mirando al espacio?', '"¿Por qué te quedas mirando al vacío?'), ('"La cabeza podría tener', '"La directora podría tener')],
 'Your $worn.over_upper.name never <<= $worn.over_upper.plural is 1 ?': [('? "sale" : "salió">> libre del gancho', '? "se sueltan" : "se suelta">> del gancho'), ('nunca <<=', 'no <<=')],
 'You shriek and clutch your stomach, and the prisoner backs away.': [('"Alguien levante a <<him>>. Tenemos que llevar a <<him>> a los guardias."', '"Que alguien l<<po>> levante. Tenemos que llevarl<<po>> con los guardias."')],
 '<span class="blue">Your performance is competent,</span>': [('Te sientes como un bailarín aceptable,</span> pero', 'Tu actuación es competente,</span> y')],
 '<span class="lewd">It\'s a collar with a leash,</span>': [('y tú eres suavemente tirado por ella.', 'y alguien tira de ella con suavidad.')],
 'Part of the frame has burn marks': [('una gran herida en el lienzo', 'un gran corte en el lienzo')],
 '"Nice set up you got," <<he>> continues.': [('"Buena configuración que tienes,"', '"Bonito lugar te armaste",')],
 'Avery pushes you away, and reclines on the sofa.': [('"Eres un coqueto"', '"Te encanta provocar"')],
 '"I\'m looking for work," you say. "Are you hiring?"': [('"¿Estás contratando?"', '"¿Están contratando?"')],
 'A quick strike from your whip': [('Un arma una vez usada para dañarla, ahora siendo usada para protegerla.', 'El arma que alguna vez la lastimó ahora la protege.')],
}
hechos = 0
for en_ini, reps in C.items():
    ks = [k for k in d if k.startswith(en_ini)]
    for k in ks:
        v = d[k]
        for a, b in reps:
            if a in v: v = v.replace(a, b)
        if v != d[k]: d[k] = v; hechos += 1
    if not ks: print('no encontrada:', en_ini[:60])
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False)
print('líneas corregidas:', hechos)

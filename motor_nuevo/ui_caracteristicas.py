"""Características: frases que el juego arma por pedazos (preText + description + postText) y quedaban en inglés:
cabello, semen, leche, humedad, pureza, físico. Genera entradas de pasaje_literales.json (línea completa del armado -> español)
para el pasaje "Characteristics". Correr después de armar (lee el armado actual) y volver a armar."""
import re, html, json, sys
sys.stdout.reconfigure(encoding='utf-8')
from pathlib import Path
M = Path(__file__).resolve().parent
t = (M.parent / 'Degrees of Lewdity' / 'Degrees of Lewdity - Espanol.html').read_text(encoding='utf-8')
P = {html.unescape(m.group(1)): html.unescape(m.group(2)) for m in re.finditer(r'<tw-passagedata[^>]*name="([^"]*)"[^>]*>(.*?)</tw-passagedata>', t, re.S)}
lineas = [l.strip() for l in P['Characteristics'].split('\n')]

SUST = [  # (en el texto de la línea, reemplazo) — se aplican solo a las líneas que contienen el primero
    # cabello: "Al natural, tu cabello <color> te llega hasta los hombros"
    ("preText: 'Your ',", "preText: 'Tu cabello ',"),
    ("postText: ' hair is short.'", "postText: ' es corto.'"),
    ("preText: 'When left natural, your extremely long ',", "preText: 'Al natural, tu larguísimo cabello ',"),
    ("preText: 'When left natural, your very long ',", "preText: 'Al natural, tu muy largo cabello ',"),
    ("preText: 'When left natural, your long ',", "preText: 'Al natural, tu largo cabello ',"),
    ("preText: 'When left natural, your ',", "preText: 'Al natural, tu cabello ',"),
    ("postText: 'el cabello pasa por tu barbilla, ", "postText: ' te pasa de la barbilla, "),
    ("postText: 'el cabello es bastante largo y llega", "postText: ' llega"),
    ("postText: 'el cabello es tan largo que debes tener cuidado de no tropezar con él, ", "postText: ' es tan largo que debes tener cuidado de no pisarlo, "),
    ("postText: 'el cabello ", "postText: ' te "),
    ("postText: ' llega hasta la parte alta de tu pecho", "postText: ' te llega hasta la parte alta del pecho"),
    ("hasta tus hombros", "hasta los hombros"), ("hasta tus pezones", "hasta los pezones"), ("hasta tu ombligo", "hasta el ombligo"),
    ("hasta tus muslos", "hasta los muslos"), ("hasta tus rodillas", "hasta las rodillas"), ("hasta tus tobillos", "hasta los tobillos"),
    ("hasta la parte alta de tu vientre", "hasta la parte alta del vientre"),
    # semen
    ("preText: 'You produce ',", "preText: 'Produces ',"),
    ("description: '',				postText: ' no cum.'", "description: '',				postText: 'nada de semen.'"),
    ("postText: ' amount of cum, '", "postText: ' de semen, '"),
    ("description: 'a tiny',", "description: 'una cantidad minúscula',"), ("description: 'a small',", "description: 'una cantidad pequeña',"),
    ("description: 'a limited',", "description: 'una cantidad limitada',"), ("description: 'a decent',", "description: 'una cantidad decente',"),
    ("description: 'a large',", "description: 'una cantidad grande',"), ("description: 'a huge',", "description: 'una cantidad enorme',"),
    ("description: 'a prodigious',", "description: 'una cantidad prodigiosa',"),
    # leche
    ("preText: 'Your <<breasts>> produce a ', postText: ' amount of milk, '", "preText: 'Tus <<breasts>> producen una cantidad ', postText: ' de leche, '"),
    ("description: 'tiny'}", "description: 'minúscula'}"), ("description: 'small'}", "description: 'pequeña'}"),
    ("description: 'limited'}", "description: 'limitada'}"), ("description: 'decent'}", "description: 'decente'}"),
    ("description: 'large'}", "description: 'grande'}"), ("description: 'huge'}", "description: 'enorme'}"),
    ("description: 'prodigious'}", "description: 'prodigiosa'}"),
    # lo que queda (semen y leche)
    ('preText: "but you\\\'re ",', 'preText: "pero ",'), ('preText: "and you\\\'ve ",', 'preText: "y ",'),
    ('preText: "and you have ",', 'preText: "y ",'), ('preText: "and you\\\'re ",', 'preText: "y ",'),
    ("description: 'almost empty. '", "description: 'casi no te queda. '"), ("description: ' almost empty.'", "description: 'casi no te queda.'"),
    ("description: 'running out. '", "description: 'se te está acabando. '"), ("description: ' running out.'", "description: 'se te está acabando.'"),
    ("description: 'running low. '", "description: 'te queda poco. '"), ("description: ' running low.'", "description: 'te queda poco.'"),
    ("description: 'about half left. '", "description: 'te queda como la mitad. '"), ("description: ' about half left.'", "description: 'te queda como la mitad.'"),
    ("description: 'plenty left. '", "description: 'te queda bastante. '"), ("description: ' plenty left.'", "description: 'te queda bastante.'"),
    ("description: 'almost full. '", "description: 'tu reserva está casi llena. '"), ("description: ' almost full.'", "description: 'tu reserva está casi llena.'"),
    ("description: 'full to the brim. '", "description: 'tu reserva está llena hasta el tope. '"), ("description: ' full to the brim.'", "description: 'tu reserva está llena hasta el tope.'"),
    # humedad: "En tu vagina hay poca humedad." (sin concordancia de género con el órgano)
    ("preText: 'Your vagina is ',", "preText: 'Tu vagina tiene ',"), ("preText: 'Your penis is ',", "preText: 'Tu pene tiene ',"),
    ("preText: 'Your ass is ',", "preText: 'Tu ano tiene ',"),
    ("description: 'dry.',", "description: 'cero humedad.',"), ("description: 'a little slick.',", "description: 'un poco de humedad.',"),
    ("description: 'slick.',", "description: 'algo de humedad.',"), ("description: 'moist.',", "description: 'bastante humedad.',"),
    ("description: 'wet.',", "description: 'mucha humedad.',"), ("description: 'dripping.',", "description: 'tanta humedad que gotea.',"),
    ("description: 'drenched.',", "description: 'tanta humedad que chorrea.',"),
    ("description: 'well-lubricated.',", "description: 'lubricación de sobra.',"),
    ('" Insertions may be difficult."', '" Las inserciones pueden ser difíciles."'),
    ('" It shouldn\\\'t have much trouble sliding into places, even at your size."', '" No debería costarle deslizarse dentro, incluso con tu tamaño."'),
    ('pene más pequeños', 'penes más pequeños'),
    # pureza y físico
    ("description: 'You feel soiled.'", "description: 'Te sientes manchado/a.'"),
    ('description: "You don\\\'t feel entirely pure."', 'description: "No te sientes del todo puro/a."'),
    ('description: `You are ${$player.bodyshape === "soft" ? "malnourished" : "emaciated"}.`', 'description: `Estás ${$player.bodyshape === "soft" ? "desnutrido/a" : "demacrado/a"}.`'),
]
out = {}
for l in lineas:
    n = l
    for a, b in SUST:
        if a in n: n = n.replace(a, b)
    if n != l: out[l] = n
L = json.load(open(M / 'pasaje_literales.json', encoding='utf-8'))
L.setdefault('Characteristics', {}).update(out)
json.dump(L, open(M / 'pasaje_literales.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('líneas de Características corregidas:', len(out))
for a, b in list(out.items()): print('  ', b[:150])

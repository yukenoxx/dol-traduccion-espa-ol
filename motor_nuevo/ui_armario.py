"""Mensajes del armario al ponerse un conjunto (Widgets Outfits: <<run Object.entries(_notEquipped)...>>), que Qwen dejó a
medias: se rehace el bloque entero desde el ORIGINAL cambiando solo los textos, y se registra en pasaje_literales.json con
la versión actual del armado como clave. Correr después de armar y volver a armar."""
import re, html, json, sys
sys.stdout.reconfigure(encoding='utf-8')
from pathlib import Path
M = Path(__file__).resolve().parent; B = M.parent / 'Degrees of Lewdity'
def P(f):
    t = (B / f).read_text(encoding='utf-8')
    return {html.unescape(m.group(1)): html.unescape(m.group(2)) for m in re.finditer(r'<tw-passagedata[^>]*name="([^"]*)"[^>]*>(.*?)</tw-passagedata>', t, re.S)}
O, E = P('Degrees of Lewdity 0.5.13.8.html'), P('Degrees of Lewdity - Espanol.html')
def bloque(v):
    i = v.find('<<set _wardrobeName to'); j = v.find('})>>', i) + 4
    return v[i:j]
en, es_actual = bloque(O['Widgets Outfits']), bloque(E['Widgets Outfits'])
T = [
    ('$wardrobes[_locationName].name + (!$wardrobes[_locationName].name.includes("locker") ? " wardrobe" : "")',
     '($wardrobes[_locationName].name.includes("locker") ? "casillero" : "armario")'),
    ('"You were unable to find any ",', '"No encontraste ",'),
    ('" in your " + _wardrobeName + " to replace what you\'re already wearing."', '" en tu " + _wardrobeName + " para reemplazar lo que ya traes puesto."'),
    ('" in your " + _wardrobeName + "."', '" en tu " + _wardrobeName + "."'),
    ('"Your <<bellyDescription \'pc\'>> is too large to wear your ",', '"Tu <<bellyDescription \'pc\'>> está demasiado grande para ponerte ",'),
    ('"Your pregnant body is too sensitive to wear your ",', '"Tu cuerpo embarazado está demasiado sensible para ponerte ",'),
    ('" as the slime in your ear did not permit it."', '" porque el limo de tu oído no te lo permitió."'),
    ('" as the slime in your ear is forcing you to go commando."', '" porque el limo de tu oído te obliga a andar sin ropa interior."'),
    ('` as the slime in your ear is only permitting more ${$earSlime.forcedDressing.type is "f" ? "feminine" : "masculine"} clothing.`',
     '` porque el limo de tu oído solo te permite ropa más ${$earSlime.forcedDressing.type is "f" ? "femenina" : "masculina"}.`'),
    ('"You were unable to equip your ",', '"No pudiste ponerte ",'),
    ('" due to not being able to remove what you\'re already wearing."', '" porque no puedes quitarte lo que ya traes puesto."'),
    ('"You were unable to unequip your ",', '"No pudiste quitarte ",'),
    ('" due to not being able to remove it on your own."', '" porque no puedes quitártelo por tu cuenta."'),
    ('"You were unable to fully equip your ",', '"No pudiste ponerte del todo ",'),
    ('" due to an unexpected issue (Error in save most likely). Discarding and replacing related items should deal with the issue."',
     '" por un problema inesperado (probablemente un error en la partida). Tirar y reemplazar las prendas relacionadas debería resolverlo."'),
    ('"You were unable to find a matching ",', '"No encontraste ",'),
    ('" in your sex toy inventory."', '" que combine en tu inventario de juguetes sexuales."'),
    ('"joiner": "or"', '"joiner": "o"'), ('"joiner": "and"', '"joiner": "y"'),
]
es = en
for a, b in T:
    if a not in es: print('  (no está)', a[:70])
    es = es.replace(a, b)
L = json.load(open(M / 'pasaje_literales.json', encoding='utf-8'))
L.setdefault('Widgets Outfits', {})[en] = es   # clave: el ORIGINAL (las cadenas de código se traducen después)
json.dump(L, open(M / 'pasaje_literales.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('bloque del armario:', len(en), 'caracteres; inglés que queda:', re.findall(r'"[A-Z][a-z]+ [a-z]+ [a-z]+[^"]*"', es)[:3])

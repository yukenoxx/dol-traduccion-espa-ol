"""Botones de la barra lateral escritos sin comillas (<<button JOURNAL>>) y el rótulo "Tip:".
Se agregan a pasaje_literales.json para cada pasaje donde aparecen."""
import json, re, html, sys
sys.stdout.reconfigure(encoding='utf-8')

BOTONES = {
 'CHARACTERISTICS': 'CARACTERÍSTICAS', 'SOCIAL': 'SOCIAL', 'TRAITS': 'RASGOS', 'JOURNAL': 'DIARIO',
 'STATS': 'ESTADÍSTICAS', 'FEATS': 'LOGROS', 'CHEATS': 'TRUCOS', 'OPTIONS': 'OPCIONES', 'SAVES': 'PARTIDAS',
 'INFORMATION': 'INFORMACIÓN', 'DEBUG': 'DEPURAR', '"DOL+ CREDITS"': '"CRÉDITOS DOL+"',
}
OTROS = {'<span class="gold">Tip:</span>': '<span class="gold">Consejo:</span>'}

t = open(r'D:\traduccion degress of lewdity\extraido\Proyecto\work\original.html', encoding='utf-8').read()
O = {html.unescape(m.group(1)): html.unescape(m.group(2)) for m in re.finditer(r'<tw-passagedata[^>]*name="([^"]*)"[^>]*>(.*?)</tw-passagedata>', t, re.S)}
p = r'D:\traduccion degress of lewdity\motor_nuevo\pasaje_literales.json'
j = json.load(open(p, encoding='utf-8'))
n = 0
for nom, cod in O.items():
    for en, es in BOTONES.items():
        k = f'<<button {en}>>'
        if k in cod:
            v = es if es.startswith('"') else f'"{es}"'
            j.setdefault(nom, {})[k] = f'<<button {v}>>'; n += 1; print(nom, k)
    for en, es in OTROS.items():
        if en in cod: j.setdefault(nom, {})[en] = es; n += 1; print(nom, en)
json.dump(j, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', n)

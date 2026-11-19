"""Estado del enemigo del vanilla 0.5.13 (Widgets State Man): "<<He>> _looks eager." -> concordancia con setup.es.parecer
(género y número del enemigo) y sujeto solo en la primera frase (salud); excitación, enojo y confianza sin repetir "Él".
Va a pasaje_literales.json (clave = línea española del armado, por alineación con el inglés)."""
import re, html, json, sys
sys.stdout.reconfigure(encoding='utf-8')

ADJ = {  # inglés -> (adjetivo para setup.es.parecer) o ('frase verbal', None)
 'eager': ('tener ganas de seguir', None), 'uncomfortable': 'incómodo', 'stung': 'dolido', 'pained': 'adolorido', 'hurt': 'herido',
 'lustful': 'lujurioso', 'horny': 'cachondo', 'aroused': 'excitado', 'stimulated': 'estimulado', 'unaroused': 'nada excitado',
 'angry': 'enojado', 'frustrated': 'frustrado', 'irritated': 'irritado', 'tense': 'tenso', 'calm': 'calmado',
 'full of suspicion': 'muy receloso', 'guarded': ('estar en guardia', None), 'wary': 'desconfiado', 'cautious': 'cauteloso',
 'alert': 'atento', 'relaxed': 'relajado', 'confident': 'confiado',
}
SALUD = {'eager', 'uncomfortable', 'stung', 'pained', 'hurt'}

def expr(en):
    a = ADJ[en]
    if isinstance(a, tuple): return f'setup.es.vp("parece", "parecen") + " {a[0]}"'
    return f'setup.es.parecer("{a}")'

t = open(r'D:\traduccion degress of lewdity\Degrees of Lewdity\Degrees of Lewdity 0.5.13.8.html', encoding='utf-8').read()
s = open(r'D:\traduccion degress of lewdity\Degrees of Lewdity\Degrees of Lewdity - Espanol.html', encoding='utf-8').read()
get = lambda x: html.unescape(re.search(r'<tw-passagedata[^>]*name="Widgets State Man"[^>]*>(.*?)</tw-passagedata>', x, re.S).group(1)).split('\n')
en, es = get(t), get(s)
assert len(en) == len(es)
d = {}
for a, b in zip(en, es):
    m = re.search(r'<span class="([\w-]+)"><<He>> _looks ([a-z ]+)\.</span>', a)
    if not m or m.group(2) not in ADJ: continue
    clase, adj = m.groups()
    if adj in SALUD: nuevo = f'<span class="{clase}"><<He>> <<print {expr(adj)}>>.</span>'
    else: nuevo = f'<span class="{clase}"><<print ({expr(adj)}).toUpperFirst()>>.</span>'
    d[b.strip()] = nuevo
p = r'D:\traduccion degress of lewdity\motor_nuevo\pasaje_literales.json'
j = json.load(open(p, encoding='utf-8')); j.setdefault('Widgets State Man', {}).update(d)
json.dump(j, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(d)); [print(' ', v) for v in list(d.values())[:4]]

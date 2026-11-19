"""Tercera tanda (17/11 noche): nombres de tentáculos al mostrarlos (setup.es.tent) y widget nudity en español."""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
M = Path(__file__).resolve().parent
TE = lambda cap, prep=None: '<<print setup.es.tent(_tentacle, ' + ('true' if cap else 'false') + (', "' + prep + '"' if prep else '') + ')>>'
T = {
    ' el _the _tentacle.fullDesc': ' ' + TE(False),
    ' de _the _tentacle.fullDesc': ' ' + TE(False, 'de'),
    ' a _the _tentacle.fullDesc': ' ' + TE(False, 'a'),
    ' del _tentacle.fullDesc': ' ' + TE(False, 'de'),
    ' al _tentacle.fullDesc': ' ' + TE(False, 'a'),
    ' la _tentacle.fullDesc': ' ' + TE(False),
    ' el _tentacle.fullDesc': ' ' + TE(False),
    '_The _tentacle.fullDesc': TE(True),
    '_the _tentacle.fullDesc': TE(False),
    '<<set _fluid to "nectar">>': '<<set _fluid to "néctar">>',
    '<<set _fluid to "fluid">>': '<<set _fluid to "fluido">>',
    '<<set _Slimy to "Sticky">>': '<<set _Slimy to "Un pegajoso">>',
    '<<set _Slimy to "Slimy">>': '<<set _Slimy to "Un viscoso">>',
    # widget nudity: "Eres consciente de tu <<nudity>>" -> "...de tu pene y tu sostén liso al descubierto"
    '"<span class=\\"lewd\\">exposed " + _genitals + "</span>. Tu pecho cubierto': '"<span class=\\"lewd\\">" + _genitals + " al descubierto</span>. Tu pecho cubierto',
    '`<span class=\\"lewd\\">exposed ${_genitals}${!$worn.under_upper.type.includes("torso_covering") ? " and " + _undertop : ""}</span>':
        '`<span class=\\"lewd\\">${_genitals}${!$worn.under_upper.type.includes("torso_covering") ? " y " + setup.es.tuPrenda(_undertop) : ""} al descubierto</span>',
    '<<set _text_output to "<span class=\\"lewd\\">exposed</span> ">>': '<<set _text_output to "">>',
    '_genitals + " y " + _breasts + "</span>"': '_genitals + " y " + _breasts + " al descubierto</span>"',
    '_genitals + " y " + _breasts + ", hecha salaz por tu comportamiento femenino</span>"': '_genitals + " y " + _breasts + " al descubierto, más llamativos por tu aspecto femenino</span>"',
    '"<span class=\\"lewd\\">" + _genitals + "</span>"': '"<span class=\\"lewd\\">" + _genitals + " al descubierto</span>"',
    '"<span class=\\"lewd\\">exposed " + _breasts + "</span>"': '"<span class=\\"lewd\\">" + _breasts + " al descubierto</span>"',
    '"<span class=\\"lewd\\">exposed " + _undies + " and " + _undertop + "</span>"': '"<span class=\\"lewd\\">" + setup.es.nomPrenda(_undies) + " y " + setup.es.tuPrenda(_undertop) + " al descubierto</span>"',
    '"<span class=\\"lewd\\">exposed " + _undertop + "</span>"': '"<span class=\\"lewd\\">" + setup.es.nomPrenda(_undertop) + " al descubierto</span>"',
    '"<span class=\\"lewd\\">exposed " + $worn.under_lower.name + "</span>"': '"<span class=\\"lewd\\">" + setup.es.nomPrenda($worn.under_lower.name) + " al descubierto</span>"',
    '"<span class=\\"lewd\\">lewd outfit</span>"': '"<span class=\\"lewd\\">atuendo indecente</span>"',
}
F = json.load(open(M / 'finales_es.json', encoding='utf-8'))
F.setdefault('*', {}).update(T)
json.dump(F, open(M / 'finales_es.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('globales:', len(F['*']))

"""Correcciones de interfaz (17/11/2026, capturas del menú de creación + recorrido del navegador):
agrega textos a pantalla_manual.json (nodos de texto exactos) y pasaje_literales.json (texto exacto dentro de un pasaje).
Se puede correr más de una vez (no duplica)."""
import json, sys
sys.stdout.reconfigure(encoding='utf-8')
from pathlib import Path
M = Path(__file__).resolve().parent

PANTALLA = {
    'Hair Length:': 'Largo del cabello:', 'Ass Size:': 'Tamaño del trasero:', 'Face Freckles:': 'Pecas en la cara:',
    'Body Freckles:': 'Pecas en el cuerpo:', 'Upper body': 'Parte superior', 'Full body': 'Todo el cuerpo',
    'Burnt orange': 'Naranja quemado', 'Strawberry blond': 'Rubio fresa', 'Soft blond': 'Rubio suave',
    'Platinum blond': 'Rubio platino', 'Ashy blond': 'Rubio cenizo', 'Blood orange': 'Naranja sangre',
    'Export': 'Exportar', 'Import': 'Importar', 'Skin tones': 'Tonos de piel', 'Beast Preferences': 'Preferencias de bestias',
    'Granular Beast Preferences': 'Preferencias detalladas de bestias',
    'General NPC Settings': 'Ajustes generales de NPC', 'Named NPC Settings': 'Ajustes de NPC con nombre',
    'Beast Settings': 'Ajustes de bestias', 'Fetish Settings': 'Ajustes de fetiches',
    'Cost and Gain Settings': 'Ajustes de costos y ganancias', 'Pregnancy Settings': 'Ajustes de embarazo',
    'Set sexual orientation': 'Definir orientación sexual', 'Ignore sexual orientation': 'Ignorar orientación sexual',
    'Save (default)': 'Guardar (predeterminado)', 'Pyjamas': 'Pijama', 'Swimwear': 'Traje de baño',   # conjuntos de ropa iniciales 'a vagina': 'una vagina', 'a pussy': 'una vagina', 'feats': 'hazañas',
}   # "Winter" NO va aquí: también es el nombre de un PNJ (la estación del menú va en pasaje_literales)
# "Unlock this boost by obtaining the 'X' feat": nodo completo (el nombre de la hazaña queda en inglés, como en Logros)
for f in ['Pocket Change', 'Perfect Record', 'Thief', 'May I have this Dance?', 'Aquanaut', 'Swift', 'Green Fingered',
          'Majordomo', 'Seductress', 'Devilish Looks', 'Seedy']:
    PANTALLA[f"Unlock this boost by obtaining the '{f}' feat"] = f"Desbloquea esta bonificación al conseguir la hazaña '{f}'"
PANTALLA["Unlock this boost by obtaining the 'Walk Like an Angel' and 'Falling, Falling, Falling...' feats"] = \
    "Desbloquea esta bonificación al conseguir las hazañas 'Walk Like an Angel' y 'Falling, Falling, Falling...'"
PANTALLA["Unlock this boost by obtaining the 'Billboard' and 'A Living Canvas' feats"] = \
    "Desbloquea esta bonificación al conseguir las hazañas 'Billboard' y 'A Living Canvas'"

LIT = {
    'Characteristics': {
        '`Your body is ${$player.bodyshape === "soft" ? "squishy" : "skinny"}.`': '`Tu cuerpo es ${$player.bodyshape === "soft" ? "blandito" : "flaco"}.`',
        '`Your body is ${$player.bodyshape === "soft" ? "soft and supple" : "lithe and slender"}.`': '`Tu cuerpo es ${$player.bodyshape === "soft" ? "suave y flexible" : "ágil y esbelto"}.`',
        '`Your body is ${$player.bodyshape === "soft" ? "well built" : "slim"}.`': '`Tu cuerpo es ${$player.bodyshape === "soft" ? "bien formado" : "delgado"}.`',
        '`Your body is ${$player.bodyshape === "soft" ? "sturdy" : "slim"} and athletic.`': '`Tu cuerpo es ${$player.bodyshape === "soft" ? "robusto" : "delgado"} y atlético.`',
        '`Your body is ${$player.bodyshape === "soft" ? "robust" : "toned"} and firm.`': '`Tu cuerpo es ${$player.bodyshape === "soft" ? "fuerte" : "tonificado"} y firme.`',
        '`Your body is ${$player.bodyshape === "soft" ? "robust" : "toned"} and powerful.`': '`Tu cuerpo es ${$player.bodyshape === "soft" ? "fuerte" : "tonificado"} y poderoso.`',
    },
    'Widgets Journal': {
        '<<print "It is " + getFormattedDate(Time.date) + ", " + Time.year + ".">>': '<<print "Es " + getFormattedDate(Time.date) + " de " + Time.year + ".">>',
    },
    'Widgets Settings': {
        '<span class="teal">Winter</span>': '<span class="teal">Invierno</span>',
        '<span class="lime-green">Spring</span>': '<span class="lime-green">Primavera</span>',
        '<span class="red">Summer</span>': '<span class="red">Verano</span>',
        '<span class="gold">Hair Length:</span>': '<span class="gold">Largo del cabello:</span>',
        '<span class="gold">Ass Size:</span>': '<span class="gold">Tamaño del trasero:</span>',
        '<span class="gold">Face Freckles:</span>': '<span class="gold">Pecas en la cara:</span>',
        '<span class="gold">Body Freckles:</span>': '<span class="gold">Pecas en el cuerpo:</span>',
        '<label>Upper body <<': '<label>Parte superior <<', '<label>Full body <<': '<label>Todo el cuerpo <<',
        '<span class="burntorange">Burnt orange</span>': '<span class="burntorange">Naranja quemado</span>',
        '"Ignore sexual orientation" : "Set sexual orientation"': '"Ignorar orientación sexual" : "Definir orientación sexual"',
        '<<subsectionSettingsTabButton "General NPC Settings"': '<<subsectionSettingsTabButton "Ajustes generales de NPC"',
        '<<subsectionSettingsTabButton "Named NPC Settings"': '<<subsectionSettingsTabButton "Ajustes de NPC con nombre"',
        '<<subsectionSettingsTabButton "Cost and Gain Settings"': '<<subsectionSettingsTabButton "Ajustes de costos y ganancias"',
        '<<link "Skin tones">>': '<<link "Tonos de piel">>',
        '<<checkbox "$settings.granularBeastControl" false true autocheck>> Granular Beast Preferences': '<<checkbox "$settings.granularBeastControl" false true autocheck>> Preferencias detalladas de bestias',
    },
}

# botones <input value="..."> (solo etiqueta; ningún código lee el valor, revisado con grep)
BOT = {'Cancel': 'Cancelar', 'Confirm Delete All': 'Confirmar borrar todo', 'Delete': 'Borrar', 'Delete All': 'Borrar todo',
       'Delete Auto': 'Borrar autoguardado', 'Export': 'Exportar', 'Load': 'Cargar', 'Save': 'Guardar', 'Reset': 'Restablecer',
       'Set': 'Aplicar', 'Bottom of Text Box': 'Final del cuadro de texto', 'Top of Text Box': 'Inicio del cuadro de texto',
       'Clear Text Box': 'Vaciar cuadro de texto', 'Copy Text Area': 'Copiar texto', 'Get Save Data': 'Obtener datos de la partida',
       'Load Save Data': 'Cargar datos de la partida', 'Save to file': 'Guardar en archivo', 'Get Settings Data': 'Obtener datos de ajustes',
       'Load Settings Data': 'Cargar datos de ajustes', 'Load External Export File': 'Cargar archivo exportado'}
for pas in ['Saves overlay', 'Saves Export/Import Overlay', 'Options Overlay', 'Widgets Settings']:
    for en, es in BOT.items():
        LIT.setdefault(pas, {})[f'value="{en}"'] = f'value="{es}"'
p = M / 'pantalla_manual.json'; d = json.load(open(p, encoding='utf-8'))
d.pop('Winter', None)
n1 = sum(1 for k in PANTALLA if d.get(k) != PANTALLA[k]); d.update(PANTALLA)
json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
p = M / 'pasaje_literales.json'; L = json.load(open(p, encoding='utf-8')); n2 = 0
for pas, t in LIT.items():
    L.setdefault(pas, {})
    for k, v in t.items():
        if L[pas].get(k) != v: L[pas][k] = v; n2 += 1
json.dump(L, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('pantalla_manual +', n1, '| pasaje_literales +', n2)

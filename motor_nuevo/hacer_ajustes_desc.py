"""Descripciones de los deslizadores de ajustes del vanilla (Widgets Settings, dentro de <<script>>): "All NPCs will be male"...
Cada frase se escribe en limpio con "<>" en el lugar de cada <span class='X inline-colour'> (mismo orden que el inglés);
se reconstruye la línea con los mismos colores y va a pasaje_literales.json. Más tres textos sueltos de la pantalla de inicio."""
import json, re, html, sys
sys.stdout.reconfigure(encoding='utf-8')

ES = {
 "${Beasts} sexual preferences will be <>randomly</span> split.": "Las preferencias sexuales de ${beasts} se repartirán <>al azar</span>.",
 "${Beasts} will be <>evenly</span> split between <>male</span> and <>female</span> genders.": "${Beasts} se repartirán <>por igual</span> entre <>machos</span> y <>hembras</span>.",
 "<>${100 - v}%</span> of <>female beasts</span> and <>${v}%</span> of <>male beasts</span> will be <>attracted to men</span>.": "El <>${100 - v}%</span> de las <>bestias hembra</span> y el <>${v}%</span> de las <>bestias macho</span> sentirán <>atracción por los hombres</span>.",
 "<>${100 - v}%</span> of <>female beasts</span> and <>${v}%</span> of <>male beasts</span> will be <>attracted to women</span>.": "El <>${100 - v}%</span> de las <>bestias hembra</span> y el <>${v}%</span> de las <>bestias macho</span> sentirán <>atracción por las mujeres</span>.",
 "<>${100 - v}%</span> of <>female</span> and <>${v}%</span> of <>male</span> will be <>attracted to women</span>.": "El <>${100 - v}%</span> de las <>hembras</span> y el <>${v}%</span> de los <>machos</span> sentirán <>atracción por las mujeres</span>.",
 "<>${100 - v}%</span> of <>females</span> and <>${v}%</span> of <>males</span> will be <>attracted to men</span>.": "El <>${100 - v}%</span> de las <>hembras</span> y el <>${v}%</span> de los <>machos</span> sentirán <>atracción por los hombres</span>.",
 "<>${100 - v}%</span> of <>women</span> and <>${v}%</span> of <>men</span> will be <>attracted to men</span>.": "El <>${100 - v}%</span> de las <>mujeres</span> y el <>${v}%</span> de los <>hombres</span> sentirán <>atracción por los hombres</span>.",
 "<>${100 - v}%</span> of <>women</span> and <>${v}%</span> of <>men</span> will be <>attracted to women</span>.": "El <>${100 - v}%</span> de las <>mujeres</span> y el <>${v}%</span> de los <>hombres</span> sentirán <>atracción por las mujeres</span>.",
 "<>${v}%</span> chance to appear as a monster girl or boy.": "<>${v}%</span> de probabilidad de aparecer como chica o chico monstruo.",
 "<>${v}%</span> of ${beasts} will be <>male</span>.": "El <>${v}%</span> de ${beasts} serán <>machos</span>.",
 "<>${v}%</span> of ${beasts} will prefer the <>opposite sex</span>.": "El <>${v}%</span> de ${beasts} preferirán el <>sexo opuesto</span>.",
 "<>${v}%</span> of NPCs will be <>male</span>.": "El <>${v}%</span> de los NPC serán <>hombres</span>.",
 "<>${v}%</span> of NPCs will prefer the <>opposite sex</span>.": "El <>${v}%</span> de los NPC preferirán el <>sexo opuesto</span>.",
 "<>${v}%</span> of beasts will be replaced by monster people.</span>`": "El <>${v}%</span> de las bestias serán reemplazadas por gente monstruo.</span>`",
 "<>${v}%</span> of these creatures will be replaced by monster people.": "El <>${v}%</span> de estas criaturas serán reemplazadas por gente monstruo.",
 "<>75%</span> of ${beasts} will be <>male</span>.": "El <>75%</span> de ${beasts} serán <>machos</span>.",
 "<>75%</span> of ${beasts} will be <>female</span>.": "El <>75%</span> de ${beasts} serán <>hembras</span>.",
 "<>75%</span> of ${beasts} will prefer the <>opposite sex</span>.": "El <>75%</span> de ${beasts} preferirán el <>sexo opuesto</span>.",
 "<>75%</span> of ${beasts} will prefer the <>same sex</span>.": "El <>75%</span> de ${beasts} preferirán su <>mismo sexo</span>.",
 "<>75%</span> of NPCs will be <>male</span>.": "El <>75%</span> de los NPC serán <>hombres</span>.",
 "<>75%</span> of NPCs will be <>female</span>.": "El <>75%</span> de los NPC serán <>mujeres</span>.",
 "<>75%</span> of NPCs will prefer the <>opposite sex</span>.": "El <>75%</span> de los NPC preferirán el <>sexo opuesto</span>.",
 "<>75%</span> of NPCs will prefer the <>same sex</span>.": "El <>75%</span> de los NPC preferirán su <>mismo sexo</span>.",
 "<>All</span> ${beasts} will be <>male</span>.": "<>Todas</span> ${beasts} serán <>machos</span>.",
 "<>All</span> ${beasts} will be <>female</span>.": "<>Todas</span> ${beasts} serán <>hembras</span>.",
 "<>All</span> ${beasts} will prefer the <>opposite sex</span>.": "<>Todas</span> ${beasts} preferirán el <>sexo opuesto</span>.",
 "<>All</span> ${beasts} will prefer the <>same sex</span>.": "<>Todas</span> ${beasts} preferirán su <>mismo sexo</span>.",
 "<>All</span> <>female beasts</span> and <>no</span> <>male beasts</span> will be <>attracted to men</span>.": "<>Todas</span> las <>bestias hembra</span> y <>ninguna</span> de las <>bestias macho</span> sentirán <>atracción por los hombres</span>.",
 "<>All</span> <>female beasts</span> and <>no</span> <>male beasts</span> will be <>attracted to women</span>.": "<>Todas</span> las <>bestias hembra</span> y <>ninguna</span> de las <>bestias macho</span> sentirán <>atracción por las mujeres</span>.",
 "<>All</span> <>females</span> and <>no</span> <>males</span> will be <>attracted to men</span>.": "<>Todas</span> las <>hembras</span> y <>ninguno</span> de los <>machos</span> sentirán <>atracción por los hombres</span>.",
 "<>All</span> <>females</span> and <>no</span> <>males</span> will be <>attracted to women</span>.": "<>Todas</span> las <>hembras</span> y <>ninguno</span> de los <>machos</span> sentirán <>atracción por las mujeres</span>.",
 "<>All</span> <>women</span> and <>no</span> <>men</span> will be <>attracted to men</span>.": "<>Todas</span> las <>mujeres</span> y <>ninguno</span> de los <>hombres</span> sentirán <>atracción por los hombres</span>.",
 "<>All</span> <>women</span> and <>no</span> <>men</span> will be <>attracted to women</span>.": "<>Todas</span> las <>mujeres</span> y <>ninguno</span> de los <>hombres</span> sentirán <>atracción por las mujeres</span>.",
 "<>All</span> NPCs will be <>male</span>.": "<>Todos</span> los NPC serán <>hombres</span>.",
 "<>All</span> NPCs will be <>female</span>.": "<>Todos</span> los NPC serán <>mujeres</span>.",
 "<>All</span> NPCs will prefer the <>opposite sex</span>.": "<>Todos</span> los NPC preferirán el <>sexo opuesto</span>.",
 "<>All</span> NPCs will prefer the <>same sex</span>.": "<>Todos</span> los NPC preferirán su <>mismo sexo</span>.",
 "<>All</span> other victims you encounter will be <>male</span>.": "<>Todas</span> las otras víctimas que encuentres serán <>hombres</span>.",
 "<>All</span> other victims you encounter will be <>female</span>.": "<>Todas</span> las otras víctimas que encuentres serán <>mujeres</span>.",
 "<>All</span> will be <>male</span>.": "<>Todos</span> serán <>machos</span>.",
 "<>All</span> will be <>female</span>.": "<>Todas</span> serán <>hembras</span>.",
 "<>Always</span> a monster girl or boy.": "<>Siempre</span> una chica o un chico monstruo.",
 "<>Always</span> a real beast.": "<>Siempre</span> una bestia de verdad.",
 "<>Half</span> of all beasts will be replaced by monster people.": "La <>mitad</span> de las bestias serán reemplazadas por gente monstruo.",
 "<>Half</span> of these creatures will be replaced by monster people.": "La <>mitad</span> de estas criaturas serán reemplazadas por gente monstruo.",
 "<>No</span> <>female beasts</span> and <>all</span> <>male beasts</span> will be <>attracted to men</span>.": "<>Ninguna</span> de las <>bestias hembra</span> y <>todas</span> las <>bestias macho</span> sentirán <>atracción por los hombres</span>.",
 "<>No</span> <>female beasts</span> and <>all</span> <>male beasts</span> will be <>attracted to women</span>.": "<>Ninguna</span> de las <>bestias hembra</span> y <>todas</span> las <>bestias macho</span> sentirán <>atracción por las mujeres</span>.",
 "<>No</span> <>females</span> and <>all</span> <>males</span> will be <>attracted to men</span>.": "<>Ninguna</span> de las <>hembras</span> y <>todos</span> los <>machos</span> sentirán <>atracción por los hombres</span>.",
 "<>No</span> <>females</span> and <>all</span> <>males</span> will be <>attracted to women</span>.": "<>Ninguna</span> de las <>hembras</span> y <>todos</span> los <>machos</span> sentirán <>atracción por las mujeres</span>.",
 "<>No</span> <>women</span> and <>all</span> <>men</span> will be <>attracted to men</span>.": "<>Ninguna</span> de las <>mujeres</span> y <>todos</span> los <>hombres</span> sentirán <>atracción por los hombres</span>.",
 "<>No</span> <>women</span> and <>all</span> <>men</span> will be <>attracted to women</span>.": "<>Ninguna</span> de las <>mujeres</span> y <>todos</span> los <>hombres</span> sentirán <>atracción por las mujeres</span>.",
 "<>Everyone is allergic to latex and safe sex.</span>": "<>Todos son alérgicos al látex y al sexo seguro.</span>",
 "Beasts will <>always</span> be monster people.": "Las bestias <>siempre</span> serán gente monstruo.",
 "Beasts will <>never</span> appear as monster people.": "Las bestias <>nunca</span> aparecerán como gente monstruo.",
 "Don't touch my neck!": "¡No me toques el cuello!",
 "Evenly <>split</span> between <>male</span> and <>female</span>.": "<>Repartidos</span> por igual entre <>machos</span> y <>hembras</span>.",
 "NPC sexual preferences will be <>randomly</span> split.": "Las preferencias sexuales de los NPC se repartirán <>al azar</span>.",
 "NPCs may <>ask</span> to write on you.": "Los NPC pueden <>pedirte</span> escribir sobre ti.",
 "NPCs may <>grab</span> you by the neck. Doesn't impede breathing.": "Los NPC pueden <>agarrarte</span> del cuello. No impide respirar.",
 "NPCs may <>not</span> write on you.": "Los NPC <>no</span> pueden escribir sobre ti.",
 "NPCs may <>forcibly</span> write on you.": "Los NPC pueden escribir sobre ti <>a la fuerza</span>.",
 "NPCs may <>forcibly</span> write on and <>tattoo</span> you.": "Los NPC pueden escribir sobre ti <>a la fuerza</span> y <>tatuarte</span>.",
 "NPCs may have and use condoms <>whenever they please</span>.": "Los NPC pueden tener y usar condones <>cuando quieran</span>.",
 "NPCs may try to <>choke</span> you during consensual intercourse.": "Los NPC pueden intentar <>asfixiarte</span> durante el sexo consensuado.",
 "NPCs may try to <>strangle</span> you during non-consensual intercourse.": "Los NPC pueden intentar <>estrangularte</span> durante el sexo no consensuado.",
 "NPCs will <>ignore</span> your genitals when perceiving your gender.": "Los NPC <>ignorarán</span> tus genitales al percibir tu género.",
 "NPCs will <>consider</span> your genitals when perceiving your gender.": "Los NPC <>tendrán en cuenta</span> tus genitales al percibir tu género.",
 "NPCs will <>judge</span> your gender based on your genitals.": "Los NPC <>juzgarán</span> tu género según tus genitales.",
 "NPCs will <>often</span> try to <>strangle</span> you during non-consensual intercourse.": "Los NPC intentarán <>a menudo</span> <>estrangularte</span> durante el sexo no consensuado.",
 "NPCs will be <>evenly</span> split between <>male</span> and <>female</span> genders.": "Los NPC se repartirán <>por igual</span> entre <>hombres</span> y <>mujeres</span>.",
 "NPCs will only have condoms if <>pregnancy</span> between them and the player is possible.": "Los NPC solo tendrán condones si es posible un <>embarazo</span> entre ellos y el jugador.",
 "Only <>you</span> may use condoms. You may still give condoms to NPCs.": "Solo <>tú</span> puedes usar condones. Aun así puedes darles condones a los NPC.",
 "Other victims you encounter will be <>evenly</span> split between <>male</span> and <>female</span> genders.": "Las otras víctimas que encuentres se repartirán <>por igual</span> entre <>hombres</span> y <>mujeres</span>.",
 "These creatures will <>always</span> be monster people.": "Estas criaturas <>siempre</span> serán gente monstruo.",
 "These creatures will <>never</span> appear as monster people.": "Estas criaturas <>nunca</span> aparecerán como gente monstruo.",
}
SPAN = r"<span class='[\w-]+ inline-colour'>"
PRE, POS = 'return `<span class="small-description">', '</span>`;'

if __name__ == '__main__':
    L = json.load(open(r'salida\desc_settings.json', encoding='utf-8'))
    out, falta = {}, 0
    for l in L:
        cuerpo = l
        if cuerpo.startswith(PRE): cuerpo = cuerpo[len(PRE):]
        if cuerpo.endswith(POS): cuerpo = cuerpo[:-len(POS)]
        limpio = re.sub(SPAN, '<>', cuerpo)
        es = ES.get(limpio)
        if es is None: falta += 1; print('FALTA:', limpio); continue
        spans = re.findall(SPAN, cuerpo)
        if es.count('<>') != len(spans): print('SPANS distintos:', limpio); continue
        it = iter(spans); es_full = re.sub('<>', lambda m: next(it), es)
        out[cuerpo] = es_full
    p = r'D:\traduccion degress of lewdity\motor_nuevo\pasaje_literales.json'
    j = json.load(open(p, encoding='utf-8')); d = j.setdefault('Widgets Settings', {})
    d.update(out)
    d['<<subsectionSettingsTabButton "Body Part Size Limits" "sizeLimits">>'] = '<<subsectionSettingsTabButton "Límites de tamaño del cuerpo" "sizeLimits">>'
    d['Body Part Size Limits <span class="tooltip-anchor'] = 'Límites de tamaño del cuerpo <span class="tooltip-anchor'
    d['For those who prefer a light-hearted lewd adventure, though the game is still dark in places. Makes all encounters consensual, and removes the pain and control stats. NPCs will always respect your wishes in encounters, and will stop when you ask.'] = 'Para quienes prefieren una aventura lasciva más ligera, aunque el juego sigue siendo oscuro en algunas partes. Hace que todos los encuentros sean consensuados y quita las estadísticas de dolor y control. Los NPC siempre respetarán tus deseos en los encuentros y se detendrán cuando se lo pidas.'
    d['const beasts = V.genericBeastSettings.monsterChance === 100 ? "monster people" : "beasts";'] = 'const beasts = V.genericBeastSettings.monsterChance === 100 ? "la gente monstruo" : "las bestias";'
    json.dump(j, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('ok', len(out), 'faltan', falta)

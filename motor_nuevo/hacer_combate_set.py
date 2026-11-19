"""Narración de combate guardada como texto dentro de <<set _otheraction/_youraction to "...">> (Widgets Actions Text y otros):
el armado la protege como código y quedaba en inglés ("is ruthlessly fucked by su pussy"). Se traduce aquí a mano y
entra en lineas_manual.json (línea completa, por texto original). También líneas de "ruthlessly fucked" que Qwen dejó mal
("cagado", "peneles", participios con género equivocado): se reescriben en voz activa para no depender del género de <<penis>>.
_their/_her = "su" (hisselect en español), _penis/_pussy = nombre en español, _skillfully/_vaginaltext = adverbio."""
import json, sys
sys.stdout.reconfigure(encoding='utf-8')

ES = [
 '<<set _action to "<<He>> mueve <<his>> mano a tu <<bottom>> y le da un apretón.">>',
 '<<set _action to "<<He>> pasa <<his>> mano por tu <<genitals>>.">>',
 '<<set _action to "<<He>> intenta jalarte a la cama con <<him>>.">>',
 '<<set _desperateaction to "el limo del oído te ordenó hacerlo">>',
 '<<set _desperateaction to "necesitas la foto">>',
 '<<set _desperateaction to "necesitas exhibirte">>',
 '<<set _otheraction to "El _beasttype embiste tu _pussy sin descanso.">>',
 '<<set _otheraction to "El _beasttype coge tu _pussy a un ritmo constante.">>',
 '<<set _otheraction to "El _beasttype entra y sale de tu _pussy con salvajismo.">>',
 '<<set _otheraction to "Con hambre, _their vagina devora tu _penis.">>',
 '<<set _otheraction to "Rítmicamente, _their vagina se traga y suelta tu _penis una y otra vez.">>',
 '<<set _otheraction to "Sin piedad, _their vagina cabalga tu _penis.">>',
 '<<set _otheraction to "Ambas vergas embisten tu _pussy sin descanso.">>',
 '<<set _otheraction to "Embisten tu _pussy sin descanso.">>',
 '<<set _otheraction to "Ambas vergas cogen tu _pussy sin piedad.">>',
 '<<set _otheraction to "Cogen tu _pussy sin piedad.">>',
 '<<set _otheraction to "Tu _pussy cede ante las embestidas repetidas de ambas vergas.">>',
 '<<set _otheraction to "Tu _pussy cede ante las embestidas repetidas.">>',
 '<<set _youraction to "Por instinto, empujas hacia atrás _skillfully mientras te acercas al clímax.">>',
 '<<set _youraction to "Por instinto, aceleras el ritmo _skillfully, con tu _penis _hammering _their vagina mientras te acercas al clímax.">>',
 '<<set _youraction to "Por instinto, metes tu _penis _skillfully, hondo y fuerte en _their vagina, mientras te acercas al clímax.">>',
 '<<set _youraction to "Por instinto, empujas _vaginaltext contra sus vergas mientras te acercas al clímax.">>',
 '<<set _youraction to "Por instinto, empujas hacia atrás _vaginaltext mientras te acercas al clímax.">>',
 '<<set _youraction to "Por instinto, meces la pelvis _vaginaltext adelante y atrás contra ambas vergas, _enjoying cada momento mientras te acercas al clímax.">>',
 '<<set _youraction to "Por instinto, meces la pelvis _vaginaltext adelante y atrás, _enjoying cada momento mientras te acercas al clímax.">>',
 '<<set _youraction to "Guiad<<po>> en parte por el instinto, mueves tu <<penis>> <<peniletext>> para controlar _her excitación mientras te acercas al clímax.">>',
 '<<set _youraction to "Guiad<<po>> en parte por el instinto, frotas tu <<penis>> <<peniletext>> contra su vagina para controlar su excitación mientras te acercas al clímax.">>',
 '<<set _youraction to "Guiad<<po>> en parte por el instinto, mueves tu <<pussy>> <<vaginaltext>> para controlar su excitación mientras te acercas al clímax.">>',
 '<<set _youraction to "Guiad<<po>> en parte por el instinto, frotas tu <<pussy>> <<vaginaltext>> contra su pene para controlar su excitación mientras te acercas al clímax.">>',
 '<<set _youraction to "Guiad<<po>> en parte por el instinto, frotas tu culo <<vaginaltext>> contra sus penes para controlar su excitación mientras te acercas al clímax.">>',
 '<<set _youraction to "Dominad<<po>> por la lujuria, meces la pelvis _vaginaltext adelante y atrás y aprietas con fuerza el pene mientras te acercas al clímax. _eagerclimax con él dentro de ti.">>',
 '<<set _youraction to "Dominad<<po>> por la lujuria, meces la pelvis _vaginaltext adelante y atrás y aprietas con fuerza los penes mientras te acercas al clímax. _eagerclimax con dos vergas dentro de ti.">>',
 '<<set _youraction to "Mueves tu <<penis>> <<peniletext>> para controlar _her excitación, intentando reducir tu malestar.">>',
 '<<set _youraction to "Mueves tu <<penis>> <<peniletext>> para controlar _her excitación.">>',
 '<<set _youraction to "Frotas tu <<penis>> <<peniletext>> contra su vagina para controlar su excitación, intentando reducir tu malestar.">>',
 '<<set _youraction to "Frotas tu <<penis>> <<peniletext>> contra su vagina para controlar su excitación.">>',
 '<<set _youraction to "Mueves tu <<pussy>> <<vaginaltext>> para controlar su excitación, intentando reducir tu malestar.">>',
 '<<set _youraction to "Mueves tu <<pussy>> <<vaginaltext>> para controlar su excitación.">>',
 '<<set _youraction to "Frotas tu <<bottom>> <<vaginaltext>> contra sus penes para controlar su excitación, intentando reducir tu malestar.">>',
 '<<set _youraction to "Frotas tu <<bottom>> <<vaginaltext>> contra sus penes para controlar su excitación.">>',
 '<<set _youraction to "Frotas tu <<pussy>> <<vaginaltext>> contra su pene para controlar su excitación, intentando reducir tu malestar.">>',
 '<<set _youraction to "Frotas tu <<pussy>> <<vaginaltext>> contra su pene para controlar su excitación.">>',
 '<<set _youraction to "Te meces _skillfully al ritmo de sus movimientos.">>',
 '<<set _youraction to "Empujas hacia atrás _skillfully al ritmo de sus movimientos.">>',
 '<<set _youraction to "Empujas hacia atrás _skillfully, intentando reducir tu malestar.">>',
 '<<set _youraction to "Deslizas tu _penis _skillfully dentro y fuera de _their vagina, al ritmo de sus movimientos.">>',
 '<<set _youraction to "Hundes tu _penis _skillfully en lo profundo de _their vagina, al ritmo de sus movimientos.">>',
 '<<set _youraction to "Te meces _vaginaltext contra el movimiento.">>',
 '<<set _youraction to "Te meces _vaginaltext al ritmo, _eagerfor el placer que sabes que viene.">>',
 '<<set _youraction to "Te meces _vaginaltext contra los movimientos de ambas vergas.">>',
 '<<set _youraction to "Te meces _vaginaltext al ritmo de ambas vergas.">>',
 '<<set _youraction to "Te meces _vaginaltext al ritmo del movimiento.">>',
 '<<set _youraction to "Empujas _vaginaltext contra ambas vergas, intentando reducir tu malestar.">>',
 '<<set _youraction to "Empujas _vaginaltext contra los movimientos de ambas vergas.">>',
 '<<set _youraction to "Empujas _vaginaltext contra los movimientos.">>',
 '<<set _youraction to "Empujas hacia atrás _vaginaltext, intentando reducir tu malestar.">>',
 '<<set _youraction to "Meces la pelvis _vaginaltext adelante y atrás, mientras aprietas el miembro de <<combatperson $vaginatarget>> y el de <<combatperson $vaginadoubletarget>> cada vez que entran en ti.">>',
 '<<set _youraction to "Meces la pelvis _vaginaltext adelante y atrás, mientras aprietas el miembro cada vez que entra en ti.">>',
]

OTRAS = {
 '<<set _hammering to either("hammering deep into", "pounding", "bottoming out in", "battering", "driving deep and hard into", "thrusting deep into", "slamming the bottom of")>>':
 '<<set _hammering to either("clavándose hasta el fondo en", "embistiendo", "tocando fondo en", "golpeando", "hundiéndose fuerte y hondo en", "entrando hasta el fondo en", "chocando contra el fondo de")>>',
 '<<set _hammering to either("hammering hard into", "pounding", "battering", "pushed fully into", "thrusting fast and hard into")>>':
 '<<set _hammering to either("clavándose con fuerza en", "embistiendo", "golpeando", "metida por completo en", "entrando rápido y fuerte en")>>',
 '<<set _enjoying to either("enjoying", "savouring", "delighting in", "relishing", "revelling in")>>':
 '<<set _enjoying to either("disfrutando", "saboreando", "gozando", "deleitándote con", "regodeándote en")>>',
 '<<set _eagerclimax to either("You\'re eager to climax", "You look forward to climaxing", "You yearn to climax", "You crave climaxing", "You want to climax")>>':
 '<<set _eagerclimax to either("Estás ansios<<po>> por venirte", "Esperas con ganas venirte", "Anhelas venirte", "Te mueres por venirte", "Quieres venirte")>>',
 '<<set _eagerfor to either("eager for", "hungry for", "yearning", "craving", "keen on", "hungering for")>>':
 '<<set _eagerfor to either("ansios<<po>> por", "anhelando", "deseando", "con hambre por", "con ganas de", "ansiando")>>',
 # "ruthlessly fucked" en texto normal: Qwen dejó "cagado", "peneles" y participios con el género equivocado
 'Your <<penis>> is ruthlessly fucked by <<their _args[0]>> mouth. Driven by instinct, you <<peniletext>> push back as you approach your peak.':
 'Te coge sin piedad con <<their _args[0]>> boca. Por instinto, empujas <<peniletext>> tu <<penis>> mientras te acercas al clímax.',
 'Your <<penis>> is ruthlessly fucked by <<their _args[0]>> mouth. You <<peniletext>> push back against the movements.':
 'Te coge sin piedad con <<their _args[0]>> boca. Empujas <<peniletext>> tu <<penis>> contra sus movimientos.',
 'Your <<penis>> is ruthlessly fucked by <<their _args[0]>> mouth. You <<peniletext>> push back, trying to reduce your discomfort.':
 'Te coge sin piedad con <<their _args[0]>> boca. Empujas <<peniletext>> tu <<penis>>, intentando reducir tu malestar.',
 'Your <<pussy>> is ruthlessly fucked by <<their _args[0]>> tongue as <<their _args[0]>> lips knead your labia. Driven by instinct, you <<vaginaltext>> push back as you approach your peak.':
 'Coge tu <<pussy>> sin piedad con <<their _args[0]>> lengua mientras sus labios te amasan los labios vaginales. Por instinto, empujas <<vaginaltext>> hacia atrás mientras te acercas al clímax.',
 'Your <<pussy>> is ruthlessly fucked by <<their _args[0]>> tongue as <<their _args[0]>> lips knead your labia. You <<vaginaltext>> push back against the movements.':
 'Coge tu <<pussy>> sin piedad con <<their _args[0]>> lengua mientras sus labios te amasan los labios vaginales. Empujas <<vaginaltext>> contra sus movimientos.',
 'Your <<pussy>> is ruthlessly fucked by <<their _args[0]>> tongue as <<their _args[0]>> lips knead your labia. You <<vaginaltext>> push back, trying to reduce your discomfort.':
 'Coge tu <<pussy>> sin piedad con <<their _args[0]>> lengua mientras sus labios te amasan los labios vaginales. Empujas <<vaginaltext>> hacia atrás, intentando reducir tu malestar.',
 'Your <<bottom>> is ruthlessly fucked by <<their _args[0]>> tongue as <<their _args[0]>> lips knead your anus. Driven by instinct, you <<analtext>> push back as you approach your peak.':
 'Te coge el ano sin piedad con <<their _args[0]>> lengua mientras sus labios te lo amasan. Por instinto, empujas <<analtext>> hacia atrás mientras te acercas al clímax.',
 'Your <<bottom>> is ruthlessly fucked by <<their _args[0]>> tongue as <<their _args[0]>> lips knead your anus. You <<analtext>> push back against the movements.':
 'Te coge el ano sin piedad con <<their _args[0]>> lengua mientras sus labios te lo amasan. Empujas <<analtext>> contra sus movimientos.',
 'Your <<bottom>> is ruthlessly fucked by <<their _args[0]>> tongue as <<their _args[0]>> lips knead your anus. You <<analtext>> push back, trying to reduce your discomfort.':
 'Te coge el ano sin piedad con <<their _args[0]>> lengua mientras sus labios te lo amasan. Empujas <<analtext>> hacia atrás, intentando reducir tu malestar.',
 'Your <<bottom>> is ruthlessly fucked by <<their _args[0]>> hand as <<their _args[0]>> finger pounds your anus. Driven by instinct, you <<analtext>> push back as you approach your peak.':
 'Te coge sin piedad con <<their _args[0]>> mano mientras su dedo te embiste el ano. Por instinto, empujas <<analtext>> hacia atrás mientras te acercas al clímax.',
 'Your <<bottom>> is ruthlessly fucked by <<their _args[0]>> hand as <<their _args[0]>> finger pounds your anus. You <<analtext>> push back against the movements.':
 'Te coge sin piedad con <<their _args[0]>> mano mientras su dedo te embiste el ano. Empujas <<analtext>> contra sus movimientos.',
 'Your <<bottom>> is ruthlessly fucked by <<their _args[0]>> hand as <<their _args[0]>> finger pounds your anus. You <<analtext>> push back, trying to reduce your discomfort.':
 'Te coge sin piedad con <<their _args[0]>> mano mientras su dedo te embiste el ano. Empujas <<analtext>> hacia atrás, intentando reducir tu malestar.',
 'Your <<pussy>> is ruthlessly fucked by both cocks.': 'Ambas vergas cogen tu <<pussy>> sin piedad.',
 'Your <<penis>> is ruthlessly fucked by <<their _args[0]>> $_pussyDesc.': 'Coge tu <<penis>> sin piedad con <<their _args[0]>> vagina.',
 'Your <<penis>> is ruthlessly fucked by <<their _args[0]>> ass. Driven by instinct, you <<peniletext>> push back as you approach your peak.':
 'Coge tu <<penis>> sin piedad con <<their _args[0]>> culo. Por instinto, empujas <<peniletext>> mientras te acercas al clímax.',
 'Your <<penis>> is ruthlessly fucked by <<their _args[0]>> ass. You <<peniletext>> push back against the movements.':
 'Coge tu <<penis>> sin piedad con <<their _args[0]>> culo. Empujas <<peniletext>> contra sus movimientos.',
 'Your <<penis>> is ruthlessly fucked by <<their _args[0]>> ass. You <<peniletext>> push back, trying to reduce your discomfort.':
 'Coge tu <<penis>> sin piedad con <<their _args[0]>> culo. Empujas <<peniletext>>, intentando reducir tu malestar.',
 'Your <<penis>> is ruthlessly fucked by <<their _args[0]>> ass.': 'Coge tu <<penis>> sin piedad con <<their _args[0]>> culo.',
 'Your anus is ruthlessly fucked by both cocks. Driven by instinct, you <<analtext>> push back as you approach your peak.':
 'Ambas vergas te cogen el ano sin piedad. Por instinto, empujas <<analtext>> hacia atrás mientras te acercas al clímax.',
 'Your anus is ruthlessly fucked by both cocks. You <<analtext>> push back against the movements.':
 'Ambas vergas te cogen el ano sin piedad. Empujas <<analtext>> contra sus movimientos.',
 'Your anus is ruthlessly fucked by both cocks. You <<analtext>> push back, trying to reduce your discomfort.':
 'Ambas vergas te cogen el ano sin piedad. Empujas <<analtext>> hacia atrás, intentando reducir tu malestar.',
 'Your anus is ruthlessly fucked by both cocks.': 'Ambas vergas te cogen el ano sin piedad.',
}

if __name__ == '__main__':
    EN = json.load(open(r'salida\set_orig.json', encoding='utf-8'))
    assert len(EN) == len(ES), (len(EN), len(ES))
    for a, b in zip(EN, ES):
        assert a.split(' to ')[0] == b.split(' to ')[0], (a, b)
        assert b.count('"') == 2, b
    p = r'D:\traduccion degress of lewdity\motor_nuevo\lineas_manual.json'
    m = json.load(open(p, encoding='utf-8'))
    m.update(dict(zip(EN, ES))); m.update(OTRAS)
    json.dump(m, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('ok', len(EN) + len(OTRAS))

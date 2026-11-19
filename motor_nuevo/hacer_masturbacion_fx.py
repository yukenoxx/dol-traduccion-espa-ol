"""Textos de masturbationEffects() (JavaScript): limo del oído, preseminal, parásito de castidad y fluidos vaginales.
Van a js_manual.json -> literales con ancla "function masturbationEffects() {". Las claves con comilla ' o ` se
reemplazan tal cual (pueden ser trozos de una plantilla de varias líneas); las demás son "..." de comillas dobles.
Las prendas (${...name}) pasan por setup.es.tuPrenda (devuelve "tu"/"tus" + nombre en español)."""
import json, sys
sys.stdout.reconfigure(encoding='utf-8')

T = {
 "'The slime in your ear makes you fight against the binds around your arms. You make no progress, <span class=\"blue\">and it gives up.</span>":
 "'El limo de tu oído te obliga a forcejear contra las ataduras de tus brazos. No logras nada, <span class=\"blue\">y se rinde.</span>",
 "'The slime in your ear feel it\\'s not worth trying to force you to masturbate in your current state, <span class=\"blue\">and it lets you go.</span>'":
 "'El limo de tu oído decide que no vale la pena obligarte a masturbarte en tu estado actual, <span class=\"blue\">y te deja en paz.</span>'",
 "'<span class=\"green\">With the loss of the control from the slime in your ear, you remove your <<penis>> from your mouth and move away.</span>'":
 "'<span class=\"green\">Al perder el control el limo de tu oído, te sacas tu <<penis>> de la boca y te apartas.</span>'",
 "'<span class=\"green\">With the loss of the control from the slime in your ear, you move away from your <<penis>>.</span>'":
 "'<span class=\"green\">Al perder el control el limo de tu oído, te apartas de tu <<penis>>.</span>'",
 "'<span class=\"green\">With the loss of the control from the slime in your ear, you move away from your chastity parasite.</span>'":
 "'<span class=\"green\">Al perder el control el limo de tu oído, te apartas de tu parásito de castidad.</span>'",
 "'<span class=\"green\">With the loss of the control from the slime in your ear, you move away from your <<pussy>>.</span>'":
 "'<span class=\"green\">Al perder el control el limo de tu oído, te apartas de tu <<pussy>>.</span>'",
 "'<span class=\"green\">With the loss of the control from the slime in your ear, you move your mouth away from your <<breasts>>.</span>'":
 "'<span class=\"green\">Al perder el control el limo de tu oído, apartas la boca de tus <<breasts>>.</span>'",
 "'<span class=\"green\">With the loss of the control from the slime in your ear, you stop squeezing your <<breasts>>.</span>'":
 "'<span class=\"green\">Al perder el control el limo de tu oído, dejas de apretar tus <<breasts>>.</span>'",
 # preseminal (pene y strap-on)
 "'Your <<penis>> bucks eagerly, and <span class=\"pink\">precum leaks from the tip</span>.'":
 "'Tu <<penis>> da un respingo ansioso, y <span class=\"pink\">el preseminal escurre de la punta</span>.'",
 "`Your <<penis>> bucks eagerly, and <span class=\"pink\">precum is trapped by your ${waterproofLower}.</span>`":
 "`Tu <<penis>> da un respingo ansioso, y <span class=\"pink\">el preseminal queda atrapado en ${setup.es.tuPrenda(waterproofLower)}.</span>`",
 "'Your <<penis>> bucks eagerly, and <span class=\"pink\">precum seeps through your <<exposedlower>>.</span>'":
 "'Tu <<penis>> da un respingo ansioso, y <span class=\"pink\">el preseminal se filtra a través de tu <<exposedlower>>.</span>'",
 "'Your <<penis>> bucks eagerly, and <span class=\"pink\">precum beads at the tip.</span>'":
 "'Tu <<penis>> da un respingo ansioso, y <span class=\"pink\">una gota de preseminal asoma en la punta.</span>'",
 "`Your <<penis>> bucks eagerly, and <span class=\"pink\">precum beads in your ${waterproofLower}.</span>`":
 "`Tu <<penis>> da un respingo ansioso, y <span class=\"pink\">se juntan gotas de preseminal en ${setup.es.tuPrenda(waterproofLower)}.</span>`",
 "'Your <<penis>> bucks eagerly, and <span class=\"pink\">your precum creates a dark spot on your <<exposedlower>>.</span>'":
 "'Tu <<penis>> da un respingo ansioso, y <span class=\"pink\">tu preseminal deja una mancha oscura en tu <<exposedlower>>.</span>'",
 "The pressure makes your <<penis>> throb.": "La presión hace que tu <<penis>> palpite.",
 "The pressure makes your <<penis>> twitch.": "La presión hace que tu <<penis>> se crispe.",
 "`Your <<penis \"strap-on\">> bucks eagerly, and <span class=\"pink\">precum leaks from the tip${":
 "`Tu <<penis \"strap-on\">> da un respingo ansioso, y <span class=\"pink\">el preseminal escurre de la punta${",
 " covering some of the insects crawling over you": ", cubriendo a algunos de los insectos que se arrastran sobre ti",
 ", covering some of the insects crawling over you": ", cubriendo a algunos de los insectos que se arrastran sobre ti",
 "`Your <<penis \"strap-on\">> bucks eagerly, and <span class=\"pink\">precum is trapped by your ${waterproofLower}.</span>`":
 "`Tu <<penis \"strap-on\">> da un respingo ansioso, y <span class=\"pink\">el preseminal queda atrapado en ${setup.es.tuPrenda(waterproofLower)}.</span>`",
 "'Your <<penis \"strap-on\">> bucks eagerly, and <span class=\"pink\">precum seeps through your <<exposedlower>>.</span>'":
 "'Tu <<penis \"strap-on\">> da un respingo ansioso, y <span class=\"pink\">el preseminal se filtra a través de tu <<exposedlower>>.</span>'",
 "`Your <<penis \"strap-on\">> bucks eagerly, and <span class=\"pink\">precum beads at the tip${":
 "`Tu <<penis \"strap-on\">> da un respingo ansioso, y <span class=\"pink\">una gota de preseminal asoma en la punta${",
 "`Your <<penis \"strap-on\">> bucks eagerly, and <span class=\"pink\">precum beads in your ${waterproofLower}.</span>`":
 "`Tu <<penis \"strap-on\">> da un respingo ansioso, y <span class=\"pink\">se juntan gotas de preseminal en ${setup.es.tuPrenda(waterproofLower)}.</span>`",
 "'Your <<penis \"strap-on\">> bucks eagerly, and <span class=\"pink\">your precum creates a dark spot on your <<exposedlower>>.</span>'":
 "'Tu <<penis \"strap-on\">> da un respingo ansioso, y <span class=\"pink\">tu preseminal deja una mancha oscura en tu <<exposedlower>>.</span>'",
 "`All your attempts to feel pleasure lead to alternating feelings of <span class=\"lewd\">pleasure</span> and <span class=\"red\">pain</span> directly to your ${formatList(":
 "`Todos tus intentos de sentir placer te provocan una alternancia de <span class=\"lewd\">placer</span> y <span class=\"red\">dolor</span> directamente en tu ${formatList(",
 # parásito de castidad
 "'<span class=\"lewd\">Your chastity parasite softly pulsates around your <<penis>>.</span>'":
 "'<span class=\"lewd\">Tu parásito de castidad palpita suavemente alrededor de tu <<penis>>.</span>'",
 "'<span class=\"lewd\">Your chastity parasite pulsates around your <<penis>>.</span>'":
 "'<span class=\"lewd\">Tu parásito de castidad palpita alrededor de tu <<penis>>.</span>'",
 "`<span class=\"lewd\">Your chastity parasite vibrates on your <<penis>>${": "`<span class=\"lewd\">Tu parásito de castidad vibra sobre tu <<penis>>${",
 "`<span class=\"lewd\">Your chastity parasite strongly vibrates on your <<penis>>${": "`<span class=\"lewd\">Tu parásito de castidad vibra con fuerza sobre tu <<penis>>${",
 " and tongue": " y tu lengua",
 # fluidos vaginales
 "'<span class=\"pink\">Juices leak from your <<pussy>>.</span>'": "'<span class=\"pink\">Tus jugos escurren de tu <<pussy>>.</span>'",
 "`<span class=\"pink\">Juices leak from your <<pussy>> and dampen your ${V.worn.under_lower.name}.</span>`":
 "`<span class=\"pink\">Tus jugos escurren de tu <<pussy>> y humedecen ${setup.es.tuPrenda(V.worn.under_lower.name)}.</span>`",
 "`<span class=\"pink\">Juices leak from your <<pussy>><<if V.underlowerwet gte 60 and V.worn.under_lower.name isnot \"naked\">>, soak through your ${V.worn.under_lower.name},<</if>> and dampen your ${V.worn.lower.name}.</span>`":
 "`<span class=\"pink\">Tus jugos escurren de tu <<pussy>><<if V.underlowerwet gte 60 and V.worn.under_lower.name isnot \"naked\">>, empapan ${setup.es.tuPrenda(V.worn.under_lower.name)},<</if>> y humedecen ${setup.es.tuPrenda(V.worn.lower.name)}.</span>`",
 "'<span class=\"pink\">Juices leak from your <<pussy>> and dampen your clothing.</span>'": "'<span class=\"pink\">Tus jugos escurren de tu <<pussy>> y humedecen tu ropa.</span>'",
 "The slime in your ear decides that it wants you to have more fun.": "El limo de tu oído decide que quiere que te diviertas más.",
}

if __name__ == '__main__':
    src = open(r'salida\mfx_van.js', encoding='utf-8').read()
    for k in T:
        q = k if k[:1] in "'`" else '"' + k + '"'
        if q not in src: print('NO ESTÁ:', k[:90])
    p = r'D:\traduccion degress of lewdity\motor_nuevo\js_manual.json'
    j = json.load(open(p, encoding='utf-8'))
    j['literales']['function masturbationEffects() {'] = T
    json.dump(j, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('ok', len(T))

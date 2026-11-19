"""Frases que la traducción dejó con género fijo (casi siempre femenino) cuando el original
es neutro y se dirige al jugador. Se agregan a pasaje_literales.json (reemplazo literal por pasaje).
<<po>>/<<pun>>/<<pel>> = género del jugador; <<o>> = género del NPC actual."""
import json, re, html, sys
sys.stdout.reconfigure(encoding='utf-8')

ARREGLOS = {
 'Widgets Speech': {
  'deja de actuar como una niña caprichosa."': 'deja de portarte como <<pun>> mocos<<po>> malcriad<<po>>."',
  '"Nada como un trabajo de tetas de una chica."': '"Nada como un trabajo de tetas de alguien tan lind<<po>>."',
 },
 'Widgets Bodywriting': {
  'quieres ser tratada como una princesa, pero eres solo una puta."': 'quieres que te traten como a una princesa, pero no eres más que <<pun>> put<<po>>."',
 },
 'Widgets Forest': {
  '"Chicos como tú no suelen llegar tan lejos en el bosque,"': '"Alguien tan lind<<po>> como tú no suele llegar tan lejos en el bosque",',
 },
 'Pub Sex 5 Finish': {
  '"Eres una buena chica, pero estoy cansado. Ve a cogerlo en otro sitio."': '"Eres buen polvo, pero estoy cansad<<o>>. Ve a putear a otro lado."',
 },
 'Pub Sex 4 Finish': {
  '"Gracias, nena.': '"Gracias, bebé.',
  'a quién ver si necesitan una puta."': 'a quién buscar si necesitan <<pun>> put<<po>>."',
 },
 'Bondage Rape Finish': {
  '"Tanta chusma no merece una chica como tú"': '"Tanta chusma no merece a alguien tan lind<<po>> como tú"',
 },
 'Whitney Shopping Centre Clothes 2 Thank': {
  'Perfecto para una chica como tú': 'Perfecto para alguien tan lind<<po>> como tú',
 },
 'Temple Confess Tutorial': {
  '"Te ves insegura de ti misma, niña."': '"Te ves insegur<<po>> de ti mism<<po>>, hij<<po>>."',
 },
 'Temple Jordan': {'"Niña", susurra.': '"Hij<<po>>", susurra.'},
 'Temple Harass Inform': {
  'fuiste atacada.': 'fuiste atacad<<po>>.',
  '"Gracias, niña,"': '"Gracias, hij<<po>>,"',
 },
 'Mansion Passout Pair': {'"Parece que la chica ha despertado."': '"Parece que ya despertó."'},
 'Widgets Avery Mansion': {'Sé un buen muchacho/a': 'Sé un encanto'},
 'Kylar Return 1': {'"Deja de llorar como una niña, estás causando escándalo"': '"Deja de lloriquear, estás haciendo una escena"'},
 'Widgets Docks': {'"¿Qué está haciendo aquí la buena chica?"': '"¿Qué hace aquí <<pel>> santit<<po>>?"'},
 'Cliff Street Prisoner Night Help': {'les lanzas una señal de "muchacho"': 'les haces una seña obscena'},
 'Widgets Tips': {'¡ES TIEMPO DE COGER A LOS CHICOS!': '¡A ECHARLE GANAS, MUCHACHOS!'},
 'Pub Avery Stones Fox End': {'Nunca vi escapar al chico de la máscara de zorro del fuego.': 'Nunca vi que escapara del incendio.'},
 'Bleeding Ward Street 2': {"'Chica'": "'Señorita'"},
 'Bleeding Ward Food 2': {'Chica<<else>>Señor': 'Señorita<<else>>Señor'},
 'MMA Gym Introduction': {'aprendas a hablar, chico.': 'aprendas a hablar, chic<<po>>.'},
 'Domus Shy Intro': {'"Con todo respeto, chico,"': '"Con todo respeto, chic<<po>>",'},
 'Skyscraper Run Rescue 2': {'"Eres valiente, chico,': '"Eres valiente, chic<<po>>,'},
 'Courtyard Crush Flirt': {'"Oye, nena,"': '"Oye, bebé",'},
 'Whitney Park Cigarette Smoke': {'"Lo sabes, nena."': '"Ya sabes, bebé."'},
 'Farm Horses Brush Grudging': {'"Gracias, nena,"': '"Gracias, bebé",'},
 'Farm Horses Brush Enthusiastic': {'"Gracias, nena,"': '"Gracias, bebé",'},
 'Sirris Shop Assistant Refuse Creeps Rape Finish': {'nena?"': 'bebé?"'},
 'Widgets Dance Speech': {'"¿Dónde puedo conseguir una chica como esta?"': '"¿Dónde puedo conseguir <<pun>> perr<<po>> así?"'},
 # "waif" = Robin (género variable) o el jugador
 "Bailey's Office Robin": {'esa despreciable muchacha': 'esa criatura despreciable'},
 'Rent First Robin Fight': {'la deuda de esta chica': 'la deuda de esta criatura'},
 'Widgets Rent': {'"Esa niña desamparada salió': '"Esa criatura desamparada salió'},
 'Avery Cards Quinn End': {'a la muchacha': 'a esta criatura'},
 'Sam Park Talk 2': {'¡Qué niña tan dulce! ¿Están tú y ella muy cerca?': '¡Qué dulzura! ¿Se llevan muy bien?'},
 'Maths Competition Angry': {'Ves al chico sentado': 'Ves a Whitney sentad<<o>>'},
 'Maths Competition Beg': {'Ves al chico sentado': 'Ves a Whitney sentad<<o>>'},
 'Maths Competition Help': {'Ves al chico sentado': 'Ves a Whitney sentad<<o>>'},
}

if __name__ == '__main__':
    t = open(r'D:\traduccion degress of lewdity\extraido\JUEGO\DoLPlus\_motor_nuevo.html', encoding='utf-8').read()
    N = {html.unescape(m.group(1)): html.unescape(m.group(2)) for m in re.finditer(r'<tw-passagedata[^>]*name="([^"]*)"[^>]*>(.*?)</tw-passagedata>', t, re.S)}
    p = r'D:\traduccion degress of lewdity\motor_nuevo\pasaje_literales.json'
    j = json.load(open(p, encoding='utf-8'))
    falta = 0
    for pas, d in ARREGLOS.items():
        cod = N.get(pas)
        for a, b in d.items():
            if cod is None or a not in cod:
                falta += 1; print('NO ESTÁ:', pas, '|', a)
            j.setdefault(pas, {})[a] = b
    json.dump(j, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('ok, faltan', falta)

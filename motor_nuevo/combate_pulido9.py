"""Novena tanda de combate (18/11): lo que dicen los PNJ (Widgets Speech) y seguía en inglés dentro de listas."""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
M = Path(__file__).resolve().parent
G = {
 '`"What a treat!"`': '`"¡Qué delicia!"`',
 '`"Stop resisting."`': '`"Deja de resistirte."`',
 '`"Yes, choke on me."`': '`"Sí, atragántate conmigo."`',
 '`"Stupid device."`': '`"Estúpido aparato."`',
 '`"Oh, you little tease."`': '`"Ay, cómo provocas."`',
 '`"Stop struggling!"`': '`"¡Deja de forcejear!"`',
 '`"I\'ll spank you raw, cutie."`': '`"Te voy a dejar las nalgas en carne viva, preciosura."`',
 '`"I\'m gonna spank your butt raw, <<girl>>."`': '`"Te voy a dejar el trasero en carne viva, <<girl>>."`',
 '`"Don\'t be shy, <<girl>>."`': '`"No seas tímid<<po>>, <<girl>>."`',
 '`"<<pShe>> está cubriendo <<pher>> face! How pathetic."`': '`"¡Se está tapando la cara! Qué patético."`',
 '`"Quit whining."`': '`"Deja de lloriquear."`',
 '`"Shut up, <<bitch>>."`': '`"Cállate, <<bitch>>."`',
 '["Yes! Yes! Give it to me! Fuck my ass!","Yes, yes! Make me your strap-on <<bitch>>!","Oh-oh-yes! I\'m nearly there, don\'t stop!"]':
   '["¡Sí! ¡Sí! ¡Dámelo! ¡Cógeme el culo!","¡Sí, sí! ¡Hazme tu <<bitch>> del strap-on!","¡Ay, ay, sí! ¡Ya casi, no pares!"]',
 '["speaks. \\"I\'ve been waiting too long for this, don\'t even think about stopping!\\"","teases. \\"Do you know how to use this toy?\\""]':
   '["habla. \\"Llevo demasiado tiempo esperando esto, ¡ni se te ocurra parar!\\"","te provoca. \\"¿Sabes usar este juguete?\\""]',
 '"Oh, sí! Justo así, mi pequeño pito!"': '"¡Ay, sí! ¡Justo así, mi juguetito!"',
 '["Yes, baby, just like that!","Oh yes! Just like that, my little fucktoy!","Your moans are so good! I\'m cumming!","Moan for me, <<bitch>>!"]':
   '["¡Sí, bebé, justo así!","¡Ay, sí! ¡Justo así, mi juguetito!","¡Qué ricos gemidos! ¡Me vengo!","¡Gime para mí, <<bitch>>!"]',
 '["Yes, baby, just like that!","Oh yes! Just like that, my little fucktoy!","Open your mouth for me, <<bitch>>.","Your drooling is so hot."]':
   '["¡Sí, bebé, justo así!","¡Ay, sí! ¡Justo así, mi juguetito!","Abre la boca para mí, <<bitch>>.","Me prende verte babear."]',
 '"<<He>> speaks. \\"Good slut, keep kissing that ass.\\""': '"<<He>> habla. \\"Buena zorra, sigue besando ese culo.\\""',
 '"<<He>> speaks. \\"Mmm. That feels good. Keep kissing my ass.\\""': '"<<He>> habla. \\"Mmm. Qué rico. Sigue besándome el culo.\\""',
 '"<<He>> speaks. \\"Kiss my ass!\\""': '"<<He>> habla. \\"¡Bésame el culo!\\""',
 '"<<He>> speaks. \\"Lick my butt, <<bitch>>!\\""': '"<<He>> habla. \\"¡Lámeme el trasero, <<bitch>>!\\""',
 '"<<He>> speaks. \\"You belong there, worshipping my ass, slut.\\""': '"<<He>> habla. \\"Ahí es donde perteneces, adorando mi culo, zorra.\\""',
 '"<<He>> speaks. \\"How does my butt taste?\\""': '"<<He>> habla. \\"¿A qué sabe mi trasero?\\""',
 '"<<He>> speaks. \\"I\'m just getting started, <<bitch>>.\\""': '"<<He>> habla. \\"Apenas estoy empezando, <<bitch>>.\\""',
 '"No seas tímida, te ayudaré a quitártelo."': '"No seas tímid<<po>>, te ayudo a quitártelo."',
 'como si fueras dueño del lugar."': 'como si fueras dueñ<<po>> del lugar."',
 '<<laughs>> en tu recién expuesto': '<<laughs>> al ver tu recién expuesto',
}
F = json.load(open(M / 'finales_es.json', encoding='utf-8'))
F.setdefault('*', {}).update(G)
json.dump(F, open(M / 'finales_es.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('globales:', len(F['*']))

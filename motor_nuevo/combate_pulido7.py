"""Séptima tanda de combate (18/11): lo que DICE el jugador en combate (Widgets Actions Text): género fijo, inglés suelto, calcos."""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
M = Path(__file__).resolve().parent
G = {
 # género del jugador en lo que dice
 '"Estoy desnudo y listo para ti."': '"Estoy desnud<<po>> y list<<po>> para ti."',
 '"Estoy totalmente expuesto y vulnerable.': '"Estoy totalmente expuest<<po>> y vulnerable.',
 '"Estoy desnudo aquí.': '"Estoy desnud<<po>> aquí.',
 '"Estoy completamente desnudo de este lado."': '"Estoy completamente desnud<<po>> de este lado."',
 '"Estoy expuesto y vulnerable al otro lado.': '"Estoy expuest<<po>> y vulnerable al otro lado.',
 'Me siento halagado."': 'Me siento halagad<<po>>."',
 '"Quieres <<print ($settings.pregnancySpeechEnabled ? "procrear" : "coger")>> ¿Yo?': '"¿Quieres <<print ($settings.pregnancySpeechEnabled ? "procrear" : "coger")>> conmigo?',
 'No me gusta estar expuesta así,': 'No me gusta estar expuest<<po>> así,',
 '"¿Me veo sabrosa?"': '"¿Me veo sabros<<po>>?"',
 '"Estoy completamente expuesta frente a un <<beasttype>>.': '"Estoy completamente expuest<<po>> frente a un <<beasttype>>.',
 'Me estás haciendo sentir raro.': 'Me estás haciendo sentir rar<<po>>.',
 '"Por favor, deja de tocarme, me sientes raro."': '"Por favor, deja de tocarme, me haces sentir rar<<po>>."',
 'rar@.': 'rar<<po>>.',
 '"¡B-Pero, ya estoy ocupad<<o>> con Kylar!"': '"¡P-pero ya estoy con Kylar!"',
 '¡Estoy obligado a Sydney': '¡Estoy comprometid<<po>> con Sydney',
 '¡Estoy atado a Sydney!': '¡Estoy unid<<po>> a Sydney!',
 '"Soy todo tuyo."': '"Soy tod<<po>> tuy<<po>>."',
 '"Estoy siendo cogida por la lengua de un <<beasttypes>>."': '"Un <<beasttypes>> me está cogiendo con la lengua."',
 '"Estoy siendo cogida por la boca de un <<beasttypes>>."': '"Un <<beasttypes>> me está cogiendo con la boca."',
 '"Yo... solo estaba supuesta para ser la presa de Eden..."': '"Yo... se suponía que era la presa de Eden..."',
 # inglés suelto y calcos
 '"Dámelo más fuerte, wuss."': '"Dámelo más fuerte, debilucho."',
 '"Dame tu mejor tiro."': '"Dame con todo."',
 '"Ganéame.': '"Gáname.',
 '"Dale un bofetón más fuerte."': '"Pégame más fuerte."',
 '"L-lick más duro."': '"L-lame más fuerte."',
 '"Es todo squirmy y viscosa."': '"Se siente todo resbaloso y viscoso."',
 '"H-más duro. Lámeme más fuerte."': '"M-más fuerte. Lámeme más fuerte."',
 '"A <<beasttypes>> el pene está dentro de mí, apareándose conmigo."': '"El pene de un <<beasttypes>> está dentro de mí, apareándose conmigo."',
 '"A <<beasttype>> se está tragando mi pene, apareándose conmigo."': '"Un <<beasttype>> se está tragando mi pene, apareándose conmigo."',
 '"A <<beasttypes>> el pene está dentro de mi culo, apareándose conmigo."': '"El pene de un <<beasttypes>> está dentro de mi culo, apareándose conmigo."',
 '"B-breed" : "F-fuck")>> con tu <<beasttype>> pene."': '"P-procrea conmigo" : "C-cógeme")>> con tu pene de <<beasttype>>."',
 'Lléname con tu <<beasttype>> lengua."': 'Lléname con tu lengua de <<beasttype>>."',
 'Envuélveme con tu <<beasttype>> lengua."': 'Envuélveme con tu lengua de <<beasttype>>."',
 '"Creo que <<beasttype>> las lenguas son las mejores."': '"Creo que las lenguas de <<beasttype>> son las mejores."',
 '"Me gustas bien, ¿no?"': '"Te gusto, ¿verdad?"',
 'mi vulva anhelarte!"': 'mi vulva te anhela!"',
 '"¡Mi Willy se siente raro cuando lo haces empujar ahí!"': '"¡Siento rarito el pito cuando lo empujas ahí!"',
 '"¡T-tócame todo a mí!"': '"¡T-tócame todo el cuerpo!"',
 '"Tan cerca... t-to... c-cumming!"': '"¡Tan cerca... m-me... v-vengo!"',
 '"Casi... S-so g-good... A-almost venirse!"': '"¡Casi... q-qué r-rico... y-ya casi me vengo!"',
 '"S-tan cerca... ¡A punto de venirse!"': '"T-tan cerca... ¡A punto de venirme!"',
 '"<<if _daddy>>_daddy_text, I<<else>>I<</if>> quiero que me ahogues."': '"<<if _daddy>>_daddy_text, q<<else>>Q<</if>>uiero que me ahorques."',
 '"Ahógame fuerte."': '"Ahórcame fuerte."',
 '>> para un trato más rudo.': '>> un trato más rudo.',
 '<<voice "moan">> por un trato más rudo.': '<<voice "moan">> pidiendo un trato más rudo.',
 '"¡Por favor, quítelo!': '"¡Por favor, quítalo!',
 '¡por favor sáquelo!"': '¡por favor, sácalo!"',
 '"¡Ni siquiera Whitney me supera tanto!"': '"¡Ni Whitney me molesta tanto!"',
 '"Sólo': '"Solo',
 'no estará satisfecho con a quién estás mirando."': 'no le va a gustar que me mires así."',
 '¡No tomes esto de <<nnpc_him "Sydney">>!"': '¡No le quites esto a Sydney!"',
 '"N-no está ahí, lo estoy guardando': '"¡N-no ahí! Lo estoy guardando',
 '"¡Déjen que Robin se vaya ahora mismo!"': '"¡Dejen que Robin se vaya ahora mismo!"',
 '"¡No voy a dejarte que te lleves a': '"¡No voy a dejar que te lleves a',
}
F = json.load(open(M / 'finales_es.json', encoding='utf-8'))
F.setdefault('*', {}).update(G)
json.dump(F, open(M / 'finales_es.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('globales:', len(F['*']))

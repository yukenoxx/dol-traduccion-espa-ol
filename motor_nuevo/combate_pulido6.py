"""Sexta tanda de combate (18/11): menú de acciones (Widgets Actions Text) y frases del jugador a animales/PNJ."""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
M = Path(__file__).resolve().parent
L = '<<print setup.es.lado(_hand)>>'
G = {
 # either de caricias (mitad inglés)
 '"aprietas su shaft entre tus dedos,"': '"aprietas su miembro entre tus dedos,"',
 '"deslizas un dedo alrededor de su groin,"': '"deslizas un dedo alrededor de su entrepierna,"',
 '"presiona sus labios entre tus dedos,"': '"aprietas sus labios entre tus dedos,"',
 '"trail a finger around su labia,"': '"recorres sus labios vaginales con un dedo,"',
 '"waving relief just out of su reach."': '"dejándole el alivio justo fuera de su alcance."',
 '"letting su arousal swell."': '"dejando que crezca su excitación."',
 '"stirring pleasure."': '"despertando su placer."',
 '"lentamente coaccionando a <<him>> hasta el clímax."': '"llevándol<<o>> poco a poco al clímax."',
 '"Es un esfuerzo mantenerse quieto, pero <<handtext>>"': '"Te cuesta mantenerte quiet<<po>>, pero <<handtext>>"',
 '"Tu mano treme mientras <<handtext>>"': '"Tu mano tiembla mientras <<handtext>>"',
 'acarresas': 'acaricias',
 'Caricias con cuidado el pene': 'Acaricias con cuidado el pene',
   '<<feettext>> sostén y frota': '<<feettext>> sostienes y frotas',
 'mientras él monta furiosamente contra ellos.': 'mientras embiste furiosamente contra ellos.',
 'Besas la piel de <<someones $_target>>, primero con la lengua.': 'Besas la piel de <<someones $_target>>, primero con la lengua.',
 'Gruñes y desnudas tus colmillos': 'Gruñes y enseñas los colmillos',
 '"No hagas daño <<nnpc_him "Robin">>!"': '"¡No le hagas daño a Robin!"',
 '"S-stop.': '"B-basta.',
 '"Todo es muy inquieto."': '"Se siente muy raro."',
 '"P-por favor... alguien ayúda..."': '"P-por favor... que alguien me ayude..."',
 '"Deja de tocar mi lugar privado así, me estás haciendo sentir raro."': '"Deja de tocarme ahí, me haces sentir rar<<po>>."',
 '"Tu lengua me hace sentir raro."': '"Tu lengua me hace sentir rar<<po>>."',
 '"¡Por favor, no lo pongas!"': '"¡Por favor, no lo metas!"',
 '¡No he sido malo contigo!': '¡No he sido mal<<po>> contigo!',
 '¡Solo quiero Robin!': '¡Solo quiero a Robin!',
 '"¡Por favor, sáquenlo!': '"¡Por favor, sácalo!',
 '"¡Por favor, lárgate de mí!': '"¡Por favor, quítate de encima!',
 '"B... pero, ¡solo dejo que Robin haga esto!"': '"P-pero... ¡solo dejo que Robin haga esto!"',
 'Tu <<bottom>> es invadida rítmicamente': 'Tu <<bottom>> es invadido rítmicamente',
 'moviendo tu <<bottom>> lejos de': 'apartando tu <<bottom>> de',
 '"Por favor, saca tu lengua."': '"Por favor, saca la lengua."',
}
F = json.load(open(M / 'finales_es.json', encoding='utf-8'))
F.setdefault('*', {}).update(G)
json.dump(F, open(M / 'finales_es.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('globales:', len(F['*']))

"""Correcciones a mano de las pantallas que más se ven (calles, parque, playa, jardín del orfanato, burdel, muelles, páramo).
Revisión línea por línea del 18/11. Reemplaza fragmentos dentro de las traducciones de salida/lineas_es.json
(copia .bak_hubs la primera vez). Se busca el fragmento en español, así que corrige todas las líneas que lo tengan."""
import json, sys, shutil
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
M = Path(__file__).resolve().parent; P = M / 'salida' / 'lineas_es.json'
if not (M / 'salida' / 'lineas_es.json.bak_hubs').exists(): shutil.copy(P, M / 'salida' / 'lineas_es.json.bak_hubs')
d = json.load(open(P, encoding='utf-8'))
R = [
 # jardín del orfanato
 ('Algunas del agua llegan al suelo vecino, cerca de las macetas de flores.', 'Parte del agua llega a la tierra de al lado, cerca de los arriates.'),
 ('Es difícil saberlo en la oscuridad, pero la primavera ha terminado.', 'Es difícil verlo en la oscuridad, pero el manantial ya está terminado.'),
 ('Se han puesto en marcha las fundaciones del invernadero.', 'Ya están puestos los cimientos del invernadero.'),
 ('deben estar cerca de romper el manantial', 'deben estar cerca de llegar al manantial'),
 ('satisfecho con sí mismo. "Acabo de terminar. ¿Cómo me salí?"', 'satisfech<<o>> de sí mism<<o>>. "Acabo de terminar. ¿Qué tal me quedó?"'),
 ('a ti para tu aprobación.', 'buscando tu aprobación.'),
 ('Espero que eso te esté bien.', 'Espero que no te moleste.'),
 ('<span class="pink"><<Hes>> intenta robar el <<print $cropTheft.crop.plural>> que plantaste!</span>', '<span class="pink">¡Está intentando robarse <<print $cropTheft.crop.plural>> que plantaste!</span>'),
 ('"Estoy atrasado con el alquiler."', '"Estoy atrasad<<o>> con la renta."'),
 ('protegiendo los parches de flores que hay debajo.', 'protegiendo los arriates de flores.'),
 # burdel
 ('Varias etapas decoran la sala abarrotada. El personal parece desorientado y sobrecargado.', 'Varios escenarios salpican la sala abarrotada. El personal se ve agobiado y con exceso de trabajo.'),
 ('"Me preguntaba cómo conseguiste ese golpe de bebé,"', '"Me preguntaba de dónde había salido esa pancita",'),
 ('"Debería haber sabido que era por trabajar en un lugar como este contigo."', '"Debí imaginar que era por trabajar en un lugar como este."'),
 ('"Sabía que eras del tipo. Tu jefe es amigo mío,"', '"Sabía que eras de esas. Tu jefe es amigo mío",'),
 ('acaricia el asiento al lado <<him>>. "Es mejor que me mantenga feliz."', 'da unas palmaditas en el asiento a su lado. "Más te vale tenerme content<<o>>."'),
 ('<<person1>>La mano <<del>> <<person>> que protege la puerta se apoya en tu hombro.', '<<person1>><<Un>> <<person>> que vigila la puerta te pone una mano en el hombro.'),
 # muelles
 ('"Lo siento, no se puede hacer, <<girl>>.', '"Lo siento, no se puede, <<girl>>.'),
 ('si les mostrabas la identificación que compraste en Briar?', 'si les mostraras la identificación que le compraste a Briar?'),
 # granja, bosque, páramo
 ('Te escondes detrás de una bala de heno para cubrir tu indecencia.', 'Te escondes detrás de un fardo de heno para cubrir tu desnudez.'),
 ('Una extraña tienda parecida a un castillo se acuna en la línea del bosque.', 'Una extraña tienda con forma de castillo se asoma entre los árboles de la orilla del bosque.'),
 ('<span class="teal">Una idea te golpea.</span>', '<span class="teal">Se te ocurre una idea.</span>'),
 ('Eso llama tu atención hacia otros como él.', 'Te hace fijarte en otros parecidos.'),
 ('Te mantienes bajo, buscando en los rincones del páramo.', 'Te agachas y buscas en los rincones del páramo.'),
 ('Te has empujado demasiado.', 'Te exigiste demasiado.'),
 ('La luz del sol de la tarde brilla en las piscinas, agitadas por la lluvia.', 'La luz de la tarde brilla en las charcas, agitadas por la lluvia.'),
 ('El sol del amanecer brilla en las piscinas, agitado por la lluvia.', 'El sol del amanecer brilla en las charcas, agitadas por la lluvia.'),
 ('Las estrellas son claras, tan lejos de la luz artificial.', 'Las estrellas se ven nítidas, tan lejos de la luz artificial.'),
 ('Un gran castillo se cierne por encima, a pesar de estar arruinado y medio hundido en la turba.', 'Un gran castillo se alza imponente, aunque está en ruinas y medio hundido en la turba.'),
 ('Estás siendo cazado.', 'Te están cazando.'),
 ('Estás siendo perseguido.', 'Te están persiguiendo.'),
 # parque y playa
 ('<i>Las noticias de tu corrida lasciva se han extendido. No corras mientras estés expuesto durante varios días si quieres que se enfríe.</i>',
  '<i>Se corrió la voz de tus carreras indecentes. Si quieres que se calmen las cosas, no corras expuest<<po>> durante varios días.</i>'),
 ('<i>Las noticias de tu corrida lasciva se han extendido. No corras mientras estés expuesto durante unos días si quieres que se enfríe.</i>',
  '<i>Se corrió la voz de tus carreras indecentes. Si quieres que se calmen las cosas, no corras expuest<<po>> durante unos días.</i>'),
 ('Pedazos de calabaza cubren el césped y las calaveras de azúcar cuelgan de las ramas.', 'Hay pedazos de calabaza por todo el pasto y cuelgan calabazas de Halloween de las ramas.'),
 ('Se están preparando las mesas listas para el concurso de tallado de calabazas.', 'Están preparando las mesas para el concurso de tallado de calabazas.'),
 ('Las mesas ya están preparadas, donde la gente practica el tallado de calabazas.', 'Ya pusieron mesas donde la gente practica el tallado de calabazas.'),
 ('Se ha establecido un altar espeluznante para exhibir la calabaza ganadora.', 'Montaron un altar espeluznante para exhibir la calabaza ganadora.'),
 ('Te mira, como si esperaras algo.', 'Te mira, como si esperara algo.'),
 ('La luna de sangre brilla a través de las hojas del árbol.', 'La luna de sangre brilla entre las hojas de los árboles.'),
 ('<<case 2>>surfing desde lejos con un traje de neopreno.', '<<case 2>>surfeando a lo lejos con un traje de neopreno.'),
 ('Prepara un vaso de limonada para ti y te envía en tu camino.', 'Te sirve un vaso de limonada y te despide.'),
 ('"¡Hey allí!" <<he>> dice. "Sólo estoy preparando mis mercancías."', '"¡Hola!", dice. "Solo estoy acomodando mi mercancía."'),
 ('Es el Día del Globo Libre." <<He>> te da un guiño', 'Es el Día del Globo Gratis." Te guiña un ojo'),
 ('<span class="red">Robin te pidió que dejaras <<nnpc_him "Robin">> solo.</span>', '<span class="red">Robin te pidió que l<<nnpc_o "Robin">> dejaras en paz.</span>'),
 ('El fango en tu oído se niega', 'El limo de tu oído se niega'),
 ('"Bueno, estoy feliz de verte de nuevo! Espero que te sientas mejor."', '"¡Bueno, qué gusto volver a verte! Espero que te sientas mejor."'),
 ('Robin parece confundido, pero', 'Robin parece confundid<<nnpc_o "Robin">>, pero'),
 ('se entierra en tu pecho.', 'hunde la cara en tu pecho.'),
 ('Tenemos que hablar de esto en casa. Cuando estés listo."', 'Tenemos que hablar de esto en casa. Cuando estés list<<po>>."'),
 ('Es Robin. <<Hes>> otro residente del orfanato. <<Hes>> siempre te admiraba, a pesar de tener aproximadamente la misma edad.',
  'Es Robin, otr<<o>> residente del orfanato. Siempre te ha admirado, aunque tienen más o menos la misma edad.'),
 ('Debemos seguir perdiéndonos el uno al otro.', 'Siempre nos andamos desencontrando.'),
 ('Se puede escuchar la conmoción en la calle High.', 'Se oye el bullicio de High Street.'),
 ('Tal vez podrías esconderte en uno de ellos.', 'Tal vez podrías esconderte en una de ellas.'),
 ('Es un lugar popular para los corredores, algunos de los cuales traen perros con ellos.', 'Es un lugar popular para salir a correr; algunos traen a sus perros.'),
 ('Es un destino popular para los corredores, algunos de los cuales traen perros con ellos.', 'Es un lugar popular para salir a correr; algunos traen a sus perros.'),
 # jardín: el pozo
 ('en una parte no atendida del jardín. Están mirando hacia abajo a algo.', 'en una parte descuidada del jardín. Miran algo en el suelo.'),
 ('sobre un círculo de piedras, casi tan alto como sus muslos.', 'junto a un círculo de piedras que les llega casi a los muslos.'),
 # dormitorio
 ('Vides verdes lascivas se retuercen en las paredes.', 'Enredaderas verdes y lascivas se retuercen en las paredes.'),
 ('Sientes que te pillaron haciendo trampa.', 'Sientes que te atraparon haciendo trampa.'),
 ('El _deco.name está sentado en una esquina.', 'El _deco.name está en una esquina.'),
 ('El _windowsill.nameCap se para amenazadoramente en el alféizar de la ventana.', '_windowsill.nameCap vigila amenazante desde el alféizar.'),
 ('Tu _windowsill.name está sentado en el alféizar de la ventana.', 'Tu _windowsill.name está en el alféizar de la ventana.'),
 ('El peluche de zorro grande actúa como una almohada adicional.', 'El peluche grande de zorro te sirve de almohada extra.'),
 ('El slime en tu cabeza está callado.', 'El limo de tu cabeza está en silencio.'),
 ('El fango quiere que', 'El limo quiere que'),
 ('La idea de salir en un estado tan lascivo de vestido te emociona.', 'La idea de salir vestid<<po>> de forma tan indecente te emociona.'),
 ('La idea de salir así acelera el pulso.', 'La idea de salir así te acelera el pulso.'),
 # orfanato: Bailey
 ('<<He>> se empuja a sí mismo contra la pared, arranca el cartel y lo arruga.', 'Se despega de la pared, arranca el cartel y lo hace bola.'),
 ('<<He>> se empuja a sí mismo contra la pared y se acerca a ti.', 'Se despega de la pared y se acerca a ti, al acecho.'),
 ('"Eres una pequeña mierda resbaladiza, ¿no?" Es Bailey. <<He>> se apoya contra la pared, pensativo en ti.', '"Qué escurridiz<<po>> eres, mocos<<po>> de mierda, ¿no?" Es Bailey. Está apoyad<<o>> contra la pared y te mira con sorna.'),
 ('"Paga tus cuotas la próxima vez', '"Paga tu cuota a tiempo la próxima vez'),
 ('"Pague sus cuotas la próxima vez para que no tengamos que pasar por esto de nuevo," <<he>> dice antes de pellizcarte la mejilla con dolor.',
  '"Paga tu cuota a tiempo la próxima vez para que no tengamos que pasar por esto de nuevo", dice antes de darte un pellizco doloroso en la mejilla.'),
 ('Deberías comprobar con <<nnpc_lo "Robin">> cuando tengas la oportunidad.', 'Deberías ir a ver cómo está cuando puedas.'),
 ('Una mano descansa sobre tu hombro por detrás.', 'Alguien te pone una mano en el hombro por detrás.'),
 ('una puerta se abre. Un <<generatey1>><<person1>><<person>> sale de su habitación.', 'una puerta se abre. <<generatey1>><<person1>><<Un>> <<person>> sale de su habitación.'),
 ('Una puerta se abre más adelante y un <<generatey1>><<person1>><<person>> sale.', 'Una puerta se abre más adelante y <<generatey1>><<person1>><<un>> <<person>> sale.'),
 ('claramente nervioso por tu estado de vestimenta.', 'claramente nervios<<o>> por cómo vas vestid<<po>>.'),
 ('"Eres amigo de Robin, ¿verdad? <<person2>><<Hes>> se ha ido por un tiempo,"', '"Eres amig<<po>> de Robin, ¿verdad? <<person2>>Lleva un tiempo fuera",'),
 ('"¿Está bien <<person2>><<he>>? ¿A dónde se fue?"', '<<person2>>"¿Va a estar bien? ¿A dónde se fue?"'),
 ('A <<person>> de limpieza te avista y echa un vistazo al cartel.', '<<Un>> <<person>> que está limpiando te ve y mira el cartel.'),
 ('Una <<person>> de servicio de limpieza te ve y se derrama su cubo de fregona.', '<<Un>> <<person>> que está limpiando te ve y tira la cubeta del trapeador.'),
 ('Escuchas los pies barajar detrás de ti.', 'Oyes pasos arrastrándose detrás de ti.'),
 ('Cada huérfano tiene al menos un regalo dirigido a él/ella.', 'Cada huérfano tiene al menos un regalo a su nombre.'),
 ('Tiene su nombre en él/ella.', 'Tiene su nombre.'),
 ('dice un anciano <<generatey2>><<personsimple>>.', 'dice <<generatey2>><<un>> <<personsimple>> mayor.'),
 ('Ninguno de los regalos parece molestar a <<him>>. "Recoge este lío",', 'Ninguno de los regalos parece molestarl<<o>>. "Recojan este desorden",'),
 ('A medida que el papel se aclara,', 'Cuando se despeja el papel,'),
 ('No lograron convencerte de intentar fumar en el desván, por lo que reclutaron a otra persona.', 'No logró convencerte de fumar en el desván, así que reclutó a alguien más.'),
 ('Te vuelves para ver Bailey acercarse a ti.', 'Te das la vuelta y ves a Bailey acercándose.'),
 ('la voz de una <<person2>><<personsimple>> desconocida,', 'la voz de <<person2>><<un>> <<personsimple>> desconocid<<o>>,'),
 ('pregunta la <<person2>><<personsimple>>.', 'pregunta <<person2>><<el>> <<personsimple>>.'),
 ('y una <<person2>><<person>> con uniforme de policía', 'y <<person2>><<un>> <<person>> con uniforme de policía'),
 ('con una túnica de cadena', 'con una cota de malla'),
 ('Ves a alguien usando una sábana sobre su cabeza. Están completamente inmóviles,', 'Ves a alguien con una sábana sobre la cabeza. Está completamente inmóvil,'),
 ('Ves a alguien usando una sábana sobre su cabeza. Están rodeados de huérfanos emocionados.', 'Ves a alguien con una sábana sobre la cabeza. Lo rodean huérfanos emocionados.'),
 # cocina y ala juvenil
 ('Los armarios altos recogen las paredes,', 'Hay alacenas altas a lo largo de las paredes,'),
 ('no estás autorizado a entrar hasta que', 'no puedes entrar hasta que'),
 ('Te echan a fuera.', 'Te echan.'),
 ('A medida que los sonidos y olores del ala juvenil te golpean, te inundas con una oleada de nostalgia.', 'Al sentir los sonidos y olores del ala juvenil, te invade una oleada de nostalgia.'),
 ('cuando estabas inconsciente del mundo exterior.', 'cuando no sabías nada del mundo exterior.'),
 ('Te sientes brevemente perdido.', 'Por un momento te sientes perdid<<po>>.'),
 ('Escuchas a un joven huérfano sollozando ligeramente.', 'Oyes a un huérfano pequeño sollozar bajito.'),
 ('<<nnpc_He "Robin">> había hecho amigos con huérfanos mayores que', 'Se había hecho amig<<nnpc_o "Robin">> de huérfanos mayores que'),
 ('Te das cuenta de que podrías ser el último amigo de Robin.', 'Te das cuenta de que podrías ser <<pel>> últim<<po>> amig<<po>> de Robin.'),
 ('pero no puedes ponerle nombre a por qué.', 'pero no sabes por qué.'),
 ('Te sientes como si debieras conocer mejor el diseño, dado cuánto tiempo estuviste aquí.', 'Sientes que deberías conocer mejor la distribución, con todo el tiempo que viviste aquí.'),
 # variables pegadas a la palabra siguiente (no se imprimían)
 ('$worn.feet.namey juntos caen al suelo', '$worn.feet.name y ambos caen al suelo'),
 ('$worn.genitals.namedesesperados', '$worn.genitals.name, desesperados'),
 ('solo tu $worn.genitals.nameque no pueden eliminar.', 'solo tu $worn.genitals.name, que no pueden quitar.'),
 # museo
 ('Winter está parado puliendo una olla de latón. <<He>> te mira con una mirada nivelada.', 'Winter está puliendo una olla de latón. Te mira fijamente, sin inmutarse.'),
 ('entras en el museo, <span class="red">y encuentras a Winter', 'Entras en el museo <span class="red">y encuentras a Winter'),
 ('Las antigüedades esparcen por el suelo, golpeadas de los pedestales', 'Hay antigüedades tiradas por el suelo, derribadas de sus pedestales'),
 ('una olla de latón sentada sola en una vitrina', 'una olla de latón sola en una vitrina'),
 ('"Quiero organizar una manifestación para que', '"Quiero hacer una demostración para que'),
 ('"Solo a quien quería ver", dice Winter', '"Justo a quien quería ver", dice Winter'),
 ('Winter coloca un dedo en la silla al lado <<lo>>.', 'Winter pone un dedo sobre la silla que tiene al lado.'),
 ('taburete de pato', 'silla de inmersión'),
 ('"Eso es exactamente lo que buscaban.', '"Exactamente eso.'),
 ('El edificio está vacío de visitantes, salvo tú.', 'No hay más visitantes que tú.'),
 # pub
 ('Te escondes en un vagón para ocultar tu <<lewdness>>.', 'Te escondes en un carrito para ocultar tu <<lewdness>>.'),
 ('Tratas de permanecer discreto, buscando a Avery.', 'Tratas de pasar desapercibid<<po>> mientras buscas a Avery.'),
 ('causando <<him>> que se tense. <<El>> <<person>> se levanta de repente y excusa a sí mismo para ir a los baños.',
  'y l<<o>> hace tensarse. <<El>> <<person>> se levanta de repente y se disculpa para ir al baño.'),
 ('"Has estado ocupada",', '"Has estado ocupad<<po>>",'),
 ('Sin embargo, es un poco sorprendente no ver a un grupo de perros cogiéndote crudos."', 'Aunque me sorprende no ver a una bola de perros cogiéndote a pelo."'),
 ('Sin embargo, es un poco sorprendente no verte siendo violada hasta la muerte."', 'Aunque me sorprende no ver que te estén cogiendo a pelo."'),
 ('Sin embargo, es un poco sorprendente verlos a todos cubiertos."', 'Aunque me sorprende verte tan tapad<<po>>."'),
 ('y en una camioneta de espera.', 'y te meten a una camioneta que espera afuera.'),
 ('No puedes beber mientras sabes que estás embarazada.', 'No te animas a beber sabiendo que estás embarazada.'),
 ('Ves a Gwylan enfurruñada en un rincón aislado. Nadie parece estar prestando atención <<nnpc_him "Gwylan">>.', 'Ves a Gwylan de mal humor en un rincón apartado. Nadie parece hacerle caso.'),
 ('ahogando la habitación en juerga.', 'llenando el local de alboroto.'),
 # pasillos de la escuela
 ('detrás de las diversas puertas de los aulas.', 'detrás de las puertas de las aulas.'),
 ('y lo tenía en mente,"', 'y lo dije en serio",'),
 ('"Las zorreras no se visten así.', '"Las zorras no se visten así.'),
 ('Dije que no había ropa de chico,', 'Dije nada de ropa de chico,'),
 ('"Supongo que eres una buena chica después de todo.', '"Supongo que eres <<pun>> <<pbuen>> <<girl>> después de todo.'),
 # patio y calles
 ('Estás destinado a estar en detención, así que si sales por ahí, te atraparán.', 'Se supone que estás castigad<<po>>, así que si sales por ahí te van a atrapar.'),
 ('Ves a Whitney colgado en la puerta.', 'Ves a Whitney pasando el rato junto a la puerta.'),
 ('Una idea te golpea.', 'Se te ocurre una idea.'),
 ('Ves una multitud de pie alrededor del supermercado.', 'Ves una multitud reunida frente al supermercado.'),
 ('Debes admitir que estar de pie desnudo en este espacio', 'Tienes que admitir que estar desnud<<po>> en este espacio'),
 ('¡Estás vestido de manera inapropiada para el público!', '¡Vas vestid<<po>> de forma muy inapropiada para estar en público!'),
 ('Puedes comprar regalos para los huérfanos aquí, <span class="blue">si tuvieras más dinero.</span>', 'Podrías comprar regalos para los huérfanos aquí, <span class="blue">si tuvieras más dinero.</span>'),
 ('La nieve acumulada durante la noche ya ha sido pisada por pisadas pesadas.', 'La nieve que cayó en la noche ya está pisoteada.'),
 ('puede abrir una puerta al lado de la estación.', 'puede abrir una puerta lateral de la comisaría.'),
 ('Viste la misma ruina en tu sueño con el hachís.', 'Viste esas mismas ruinas en tu sueño con la pipa.'),
 ('Está rodeado de andamios, y los materiales de construcción ensucian el sitio.', 'Está rodeado de andamios y hay materiales de construcción por todas partes.'),
 ('La gente conduce de vuelta al trabajo.', 'La gente vuelve a casa del trabajo.'),
 ('Robin estará encerrado en la picota', 'Robin estará encerrad<<nnpc_o "Robin">> en la picota'),
 ('No estás seguro cuándo está programada su liberación.', 'No sabes a qué hora l<<nnpc_o "Robin">> van a soltar.'),
 ('se detiene al lado de ti', 'se detiene junto a ti'),
 ('sale primero, visiblemente tenso. <<person1>><<He>> sigue a un <<person>>.', 'baja primero, visiblemente tens<<o>>. <<person1>>Detrás viene <<un>> <<person>>.'),
 ('es realmente muy conocida por nuestros servicios', 'es bien conocid<<po>> por nuestros servicios'),
 ('cuando reportaste a <<phim>>."', 'cuando l<<po>> reportaste."'),
 ('"Estás en problemas <<girl>>,"', '"Estás en problemas, <<girl>>",'),
 ('"Es mejor hacer lo que digo."', '"Más te vale hacer lo que digo."'),
 ('viene una voz familiar. Te vuelves para ver a Gwylan saliendo del café después de ti. <<Hes>> sonríe suavemente.', 'dice una voz conocida. Te das la vuelta y ves a Gwylan saliendo del café detrás de ti. Sonríe con dulzura.'),
 ('viene una voz familiar. Te giras para ver a Gwylan sentado', 'dice una voz conocida. Te das la vuelta y ves a Gwylan sentad<<o>>'),
 ('Estoy muy curioso sobre cómo haces esos bollos tan bien."', 'Me da mucha curiosidad cómo te salen tan bien esos bollos."'),
 ('Un oficial de policía comienza a tratar de dispersar a la multitud.', 'Un policía empieza a dispersar a la multitud.'),
 # calles: Connudatus, Danube, Domus, Elk, Harvest
 ('<<if $rng % 2 == 0>>reconoces al orfanato', '<<if $rng % 2 == 0>>que reconoces del orfanato'),
 ('No puedes asistir a tu puesto', 'No puedes atender tu puesto'),
 ('"Me deja boquiabierta,"', '"Me deja sin palabras",'),
 ('Te giras para ver a <<el>> <<person>> saludándote,', 'Te das la vuelta y ves a <<un>> <<person>> que te saluda,'),
 ('Antes de que te empapes <<= either("soaked","drenched")>>.', 'Antes de que te empapes.'),
 ('ves la mansión donde se supone que debes conocer a Wren.', 'ves la mansión donde quedaste de verte con Wren.'),
 ('No puedes entrar en tu estado actual de exposición.', 'No puedes entrar así de expuest<<po>>.'),
 ('Ves <<un>> <<person>> de pie fuera del orfanato con un', 'Ves a <<un>> <<person>> parad<<o>> afuera del orfanato con un'),
 ('y parece que <<he>> está tratando de calmarse después de los nervios.', 'y parece que intenta calmar los nervios.'),
 ('<span class = "blue">Lo reconoces ahora.', '<span class = "blue">Ahora l<<o>> reconoces.'),
 ('Ves a <<him>> darle un beso en los labios a Avery mientras <<he>> sube a bordo.', 'Ves cómo le da un besito en los labios a Avery mientras sube al auto.'),
 ('Nunca tuve que agradecerles por advertirme sobre Avery.', 'Nunca pude agradecerte que me advirtieras sobre Avery.'),
 ('<<El>> sostiene un volante:', 'Sostiene un volante:'),
 ('Espero que puedas hacerlo."', 'Espero que puedas venir."'),
 ('La ventana baja para revelar a un/a <<personsimple>> con un', 'La ventanilla baja y aparece <<un>> <<personsimple>> con un'),
 ('La ventana se baja para revelar', 'La ventanilla baja y ves'),
 ('a Avery, vestida y lista para el trabajo.', 'a Avery, vestid<<nnpc_o "Avery">> y list<<nnpc_o "Avery">> para el trabajo.'),
 ('"Decidí dejar a tu pequeño perro guardián atrás hoy, ya veo. ¿Acaso mordió la mano que lo alimentaba?"', '"Ya veo que hoy decidiste dejar atrás a tu perrito guardián. ¿Te mordió la mano que le da de comer?"'),
 ('«¿Dejaste a ese mocoso para que <<nnpc_he "Robin">> encontrara su propio camino a la escuela hoy?»', '«¿Hoy dejaste que ese mocoso se fuera sol<<nnpc_o "Robin">> a la escuela?»'),
 ('"Sube, te daré un paseo.', '"Sube, te doy un aventón.'),
 ('"Entra. Te daré un paseo."', '"Sube. Te doy un aventón."'),
 ('mientras echa un vistazo a tu alrededor por unos momentos', 'mientras mira a su alrededor unos momentos'),
 ('El complejo es merodeado por guardias.', 'Hay guardias rondando el complejo.'),
 ('se cierne sobre el compuesto.', 'se cierne sobre el complejo.'),
 ('y a los peatones que observan a <<him>>. "Nada que ver fo—"', 'y a los peatones que l<<o>> observan. "Aquí no hay nada que v—"'),
 ('Marchan hacia ti, agrietando sus nudillos.', 'Marchan hacia ti, tronándose los nudillos.'),
 ('sonríe oscuramente.', 'sonríe con malicia.'),
 # High Street, Oxford, Nightingale, Starfish
 ('<span class="lewd">Una idea lasciva te golpea.</span>', '<span class="lewd">Se te ocurre una idea indecente.</span>'),
 ('La nieve es iluminada por un oasis de luz alrededor del hospital.', 'Un oasis de luz ilumina la nieve alrededor del hospital.'),
 ('de tu clase de matemáticas por delante.', 'de tu clase de matemáticas más adelante.'),
 ('busca torpemente su propio, derramando', 'busca torpemente el suyo y se le cae'),
 ('"Sólo los perdedores', '"Solo los perdedores'),
 ('"Entra. Te traeré algo caliente para beber."', '"Sube. Te invito algo caliente."'),
 ('La puerta se abre, revelando un <<if $pronoun is "m">>hombre en un traje<<else>>mujer en un vestido elegante<</if>>.',
  'La puerta se abre y aparece <<if $pronoun is "m">>un hombre de traje<<else>>una mujer con un vestido elegante<</if>>.'),
 ('Un grupo de estudiantes chatea cerca.', 'Un grupo de estudiantes platica cerca.'),
 # templo
 ('Debemos asegurarnos de que sigues siendo puro. Tú y tu pareja serán purificados si no lo son."', 'Debemos asegurarnos de que sigues siendo pur<<po>>. Si no, tu pareja y tú serán purificados."'),
 ('Debemos asegurarnos de que sigues siendo puro. Serás purificado si no lo eres."', 'Debemos asegurarnos de que sigues siendo pur<<po>>. Si no, serás purificad<<po>>."'),
 ('Sabemos que eres tú el responsable, y debes ser purificado junto con <<nnpc_him "Sydney">>.', 'Sabemos que fuiste tú, y debes ser purificad<<po>> junto con Sydney.'),
 ('"Tu pareja está siendo recuperada mientras hablamos, así que no te preocupes."', '"Ya fueron por tu pareja, así que no te preocupes."'),
 ('el mismo de la tienda.', 'la misma de la tienda.'),
 ('<<He>> jadea cuando te acercas <<him>>.', 'Jadea cuando te le acercas.'),
 ('Te quedas sosteniendo una cadena de cuentas anales en terrenos sagrados. No sé qué hacer, así que las dejo en el suelo para que algún desafortunado <<monk>> las reciba.',
  'Te quedas con una cadena de cuentas anales en las manos, en terreno sagrado. Sin saber qué hacer, la dejas en el suelo para que la encuentre algún <<monk>> desafortunado.'),
 ('Alrededor su del cuello yace una cadena de cuentas anales,', 'Lleva alrededor del cuello una cadena de cuentas anales,'),
 ('"¿W-well? Dije que lo haría y lo hice."', '"¿Y-y bien? Dije que lo haría y lo hice."'),
 ('"Oh hey," <<he>> dice.', '"Ah, hola", dice.'),
 ('Me sentiría menos incómodo con compañía."', 'Me sentiría menos incómod<<nnpc_o "Sydney">> con compañía."'),
 ('Tienes todo el derecho de preocuparte por tu pupilo." <<He>> te nota. "Ah, allí <<pshe>> está.', 'Tienes todo el derecho de preocuparte por tu pupil<<po>>." Te nota. "Ah, ahí está.'),
 ('una sonrisa cálida y poco característica que se extiende por la cara de <<person1>>.', 'con una sonrisa cálida y muy poco habitual.<<person1>>'),
 ('"Me haces preocupar."', '"Me tenías preocupad<<o>>."'),
 ('<<Hes>> flanqueado por el', 'Está flanquead<<o>> por el'),
 ('dice <<person1>>, con una sonrisa practicada', '<<person1>>dice, con una sonrisa practicada'),
 ('No puedes esconderte en ella.</span>', 'No puedes esconderte en él.</span>'),
 ('Ves a Sydney sentado en un banco', 'Ves a Sydney sentad<<nnpc_o "Sydney">> en un banco'),
 ('La figura gira.', 'La figura se da la vuelta.'),
]
# línea que empieza a mitad de frase ("La ventanilla baja y ves" + "a <<un>> <<personsimple>> con un ..."): por inicio del inglés
PREFIJOS = {
 'a <<personsimple>> in a <<= $pronoun is "m" ? "suit" : "smart dress">>. It\'s Avery.': ('<<personsimple>> con un', 'a <<un>> <<personsimple>> con un'),
}
# línea de Robin que tenía el texto de otra escena (EN: "...<<His>> mouth goes falls as <<he>> sees you, and <<he>> sprints towards you.")
FIJAS = {
 'You see Robin stood behind <<his>> lemonade stand. <<His>> mouth goes falls as <<he>> sees you, and <<he>> sprints towards you.':
  'Ves a Robin parad<<o>> detrás de su puesto de limonada. Se queda con la boca abierta al verte y corre hacia ti.',
 'There is a thermometer outside your window. It reads <span class="teal"><<print Weather.toSelectedString(Weather.temperature, 0)>></span>.':
  'Hay un termómetro afuera de tu ventana. Marca <span class="teal"><<print Weather.toSelectedString(Weather.temperature, 0)>></span>.',
}
hechos = 0
for k, v in list(d.items()):
    if not isinstance(v, str): continue
    n = v
    for a, b in R:
        if a in n: n = n.replace(a, b)
    if n != v: d[k] = n; hechos += 1
# "My child" (Jordan y el templo le hablan al jugador): con género del jugador
for k, v in list(d.items()):
    if isinstance(v, str) and 'My child' in k and ('Hijo mío' in v or 'hijo mío' in v):
        d[k] = v.replace('Hijo mío', 'Hij<<po>> mí<<po>>').replace('hijo mío', 'hij<<po>> mí<<po>>'); hechos += 1
for ini, (a, b) in PREFIJOS.items():
    for k in [k for k in d if k.startswith(ini)]:
        if isinstance(d[k], str) and d[k].startswith(a): d[k] = b + d[k][len(a):]; hechos += 1
for k, v in FIJAS.items():
    if k in d and d[k] != v: d[k] = v; hechos += 1
    elif k not in d: print('no encontrada:', k[:70])
vals = [v for v in d.values() if isinstance(v, str)]
for a, b in R:
    if not any(b in v for v in vals): print('sin aplicar:', a[:70])
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False)
print('líneas corregidas:', hechos)

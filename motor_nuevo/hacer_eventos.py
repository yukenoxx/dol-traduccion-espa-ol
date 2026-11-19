"""Recordatorios de la barra lateral (questmarkers.js, const events = [...]): text / failuretext.
Van a js_manual.json -> literales (reemplazo exacto "..." dentro del arreglo). Los nombres de calles quedan en inglés."""
import json, sys
sys.stdout.reconfigure(encoding='utf-8')

EV = {
 "You have missed <<print Object.keys(V.daily.school.attended).length === 4 ? 'a lesson' : `<<number ${5 - Object.keys(V.daily.school.attended).length}>>` + ' lessons'>> today.":
 "Hoy faltaste a <<print Object.keys(V.daily.school.attended).length === 4 ? 'una clase' : `<<number ${5 - Object.keys(V.daily.school.attended).length}>>` + ' clases'>>.",
 "You have school tomorrow.": "Mañana tienes escuela.",
 "There's no school tomorrow.": "Mañana no hay escuela.",
 "You have a date with Avery <<print $avery_mansion ? 'in the mansion garage': 'on Domus Street'>> <<if Time.hour is 20>><span class='gold'>right now</span>.<<else>>at <<ampm 20 00>>.<</if>>":
 "Tienes una cita con Avery <<print $avery_mansion ? 'en la cochera de la mansión': 'en Domus Street'>> <<if Time.hour is 20>><span class='gold'>ahora mismo</span>.<<else>>a las <<ampm 20 00>>.<</if>>",
 "You didn't show up for your date with Avery.": "No llegaste a tu cita con Avery.",
 "You have a <span class='pink'>Valentine's date</span> with Avery <<if $avery_mansion>>in the mansion garage from <<ampm 21 00>><<elseif Time.hour lt 20>>on Domus Street from <<ampm 20 00>><</if>>.":
 "Tienes una <span class='pink'>cita de San Valentín</span> con Avery <<if $avery_mansion>>en la cochera de la mansión desde las <<ampm 21 00>><<elseif Time.hour lt 20>>en Domus Street desde las <<ampm 20 00>><</if>>.",
 "You have missed your Valentine's date with Avery.": "Te perdiste tu cita de San Valentín con Avery.",
 "You have a <span class='pink'>Valentine's date</span> with Poppy at the flat on Barb Street from <<ampm 20 00>>.":
 "Tienes una <span class='pink'>cita de San Valentín</span> con Poppy en el departamento de Barb Street desde las <<ampm 20 00>>.",
 "You have missed your Valentine's date with Poppy.": "Te perdiste tu cita de San Valentín con Poppy.",
 "The police station on Barb Street expects you for community service.": "La estación de policía de Barb Street te espera para el servicio comunitario.",
 "You didn't attend your community service today.": "Hoy no fuiste a tu servicio comunitario.",
 "The bait shop owner have requested that you bring back a <<print V.daily.fishing.baitShopRequestFish>>":
 "El dueño de la tienda de carnada te pidió que le lleves: <<print V.daily.fishing.baitShopRequestFish>>",
 "You were not able to complete the bait shop owner's request.": "No pudiste cumplir el encargo del dueño de la tienda de carnada.",
 "You <<print $harper_appointments.enabled ? 'have an' : 'may get an'>> appointment with Doctor Harper at the hospital today.":
 "Hoy <<print $harper_appointments.enabled ? 'tienes' : 'podrías conseguir'>> una cita con la doctora Harper en el hospital.",
 "You have missed <<print $harper_appointments.enabled ? 'an' : 'a chance to get an'>> appointment with Doctor Harper.":
 "Te perdiste <<print $harper_appointments.enabled ? 'una cita' : 'la oportunidad de conseguir una cita'>> con la doctora Harper.",
 "You're expected to perform a <<print $brothelshowdata.type>> show at the brothel today.": "Hoy te esperan en el burdel para un espectáculo: <<print $brothelshowdata.type>>.",
 "You have an escort job at <<ampm `new DateTime(V.brothel_escortjob.date).hour`>>.": "Tienes un trabajo de acompañante a las <<ampm `new DateTime(V.brothel_escortjob.date).hour`>>.",
 "You missed your escort job.": "Faltaste a tu trabajo de acompañante.",
 "Wren waits for you between <<ampm 19 00>> and <<ampm 21 00>> on Danube Street.": "Wren te espera entre las <<ampm 19 00>> y las <<ampm 21 00>> en Danube Street.",
 "You heard that smugglers are moving their goods <<switch $smuggler_location>><<case 'forest'>>through the forest<<case 'sewer'>>through the old sewers<<case 'beach'>>at the rocks near the beach<<case 'bus'>>on a bus<<default>><</switch>> tonight, before midnight.":
 "Oíste que los contrabandistas moverán su mercancía <<switch $smuggler_location>><<case 'forest'>>por el bosque<<case 'sewer'>>por las alcantarillas viejas<<case 'beach'>>en las rocas cerca de la playa<<case 'bus'>>en un autobús<<default>><</switch>> esta noche, antes de medianoche.",
 "Remy will attack the farm tonight between <<ampm 21 00>> and midnight.": "Remy atacará la granja esta noche entre las <<ampm 21 00>> y la medianoche.",
 "The adult shop on Elk Street is undergoing renovations after <<ampm 16>> today.": "La tienda para adultos de Elk Street estará en remodelación hoy después de las <<ampm 16>>.",
 "You didn't help <<if C.npc.Sydney.init>>Sydney<</if>> at the adult shop today.": "Hoy no ayudaste<<if C.npc.Sydney.init>> a Sydney<</if>> en la tienda para adultos.",
 "The science fair is being held at Cliff Street from <<ampm 9 00>> until <<ampm 18 00>>.": "La feria de ciencias se celebra en Cliff Street de <<ampm 9 00>> a <<ampm 18 00>>.",
 "The science fair has ended. You didn't attend.": "La feria de ciencias terminó. No fuiste.",
 "The science fair is being held at Cliff Street tomorrow.": "Mañana se celebra la feria de ciencias en Cliff Street.",
 "The maths competition is being held at Cliff Street from <<ampm 9 00>> until <<ampm 18 00>>.": "El concurso de matemáticas se celebra en Cliff Street de <<ampm 9 00>> a <<ampm 18 00>>.",
 "The maths competition has ended. You didn't attend.": "El concurso de matemáticas terminó. No fuiste.",
 "The maths competition is being held at Cliff Street tomorrow.": "Mañana se celebra el concurso de matemáticas en Cliff Street.",
 "The school plays are being held today at Cliff Street from <<ampm 17 00>> until <<ampm 21 00>>.": "Hoy se presentan las obras escolares en Cliff Street de <<ampm 17 00>> a <<ampm 21 00>>.",
 "The last of the school plays has finished by now. You didn't attend.": "La última obra escolar ya terminó. No fuiste.",
 "The school plays are being held at Cliff Street tomorrow.": "Mañana se presentan las obras escolares en Cliff Street.",
}

p = r'D:\traduccion degress of lewdity\motor_nuevo\js_manual.json'
j = json.load(open(p, encoding='utf-8'))
j['literales']['const events = ['] = EV
json.dump(j, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(EV))

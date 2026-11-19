"""Líneas que en inglés empiezan con "You <verbo>" y que el diccionario viejo dejó en imperativo o tercera persona
("Chatea con Poppy", "Guarda el paquete", "Mantén la calma") -> segunda persona ("Chateas", "Guardas", "Mantienes").
Solo se cambia la PRIMERA palabra de la línea y solo si está en esta tabla (verbos vistos en el juego)."""
import re

IRREG = {
    'Mantén': 'Mantienes', 'Dile': 'Le dices', 'Quédate': 'Te quedas', 'Quedate': 'Te quedas', 'Pregúntale': 'Le preguntas',
    'Muéstrale': 'Le muestras', 'Asegúrate': 'Te aseguras', 'Asegúrese': 'Te aseguras', 'Dirígete': 'Te diriges',
    'Mantente': 'Te mantienes', 'Siéntate': 'Te sientas', 'Haz': 'Haces', 'Date': 'Te das', 'Recuéstate': 'Te recuestas',
    'Sal': 'Sales', 'Cepíllate': 'Te cepillas', 'Concéntrate': 'Te concentras', 'Vete': 'Te vas', 'Pon': 'Pones',
    'Acércate': 'Te acercas', 'Tómate': 'Te tomas', 'Cuentale': 'Le cuentas', 'Cuéntale': 'Le cuentas', 'Díselo': 'Se lo dices',
    'Dale': 'Le das', 'Inclínate': 'Te inclinas', 'Inténtalo': 'Lo intentas', 'Mírala': 'La miras', 'Llévalo': 'Lo llevas',
    'Deshazte': 'Te deshaces', 'Hazte': 'Te haces', 'Ten': 'Tienes', 'Espere': 'Esperas', 'Tire': 'Tiras', 'Gire': 'Giras',
    'Pida': 'Pides', 'Recorra': 'Recorres', 'Permanezca': 'Permaneces', 'Sígueme': 'Me sigues', 'Sostiene': 'Sostienes', 'Chatea': 'Platicas',
}
REG = set('''Mira Sigue Descansa Coloca Baja Chatea Camina Presiona Frota Toma Espera Corre Da Sacude Continúa Deja Sube Entra Examina
Sonríe Tira Vuelve Lame Regresa Bebe Gira Limpia Abre Quita Emerge Rompe Pide Cierra Vierte Inclina Mete Aterriza Observa Pasa
Levanta Aguanta Piensa Comienza Golpea Busca Navega Trata Vislumbra Fija Cruza Alcanza Abraza Echa Inserta Aprovecha Intenta Vigila
Borra Ignora Extiende Frunce Dobla Menea Inhala Exhala Explora Suelta Escucha Calma Obedece Disfruta Revisa Evita Descorcha Encuentra
Informa Recupera Señala Esquiva Escanea Introduce Gime Pregunta Barre Teje Guarda Elogia Enfatiza Relaja Duda Negocia Explica Muestra
Resiste Parpadea Huye Retrocede Refleja Patina Agarra Decide Reúne Lleva Surge Soporta Cubre Desecha Prueba Llama Suspira Corretea
Firma Derriba Reprende Hace Marca Investiga Devuelve Celebra Etiqueta Talla Desenvaina Blande Atrae Voltea Desvía Arremete Desliza
Comprueba Recurre Ruge Empuja Despierta Aparta Copia Encubre Entrega Drena Rechaza Silba Reanuda Lava Trae Escribe Agradece Mece
Empieza Destapa Finge Domina Frena Enrolla Estabiliza Aleja Puede Parece Ofrece Acaricia Agita Apoya Arrastra Ayuda Cae Cambia Carga
Coge Come Cuenta Dice Dirige Echa Enciende Ensucia Entrega Escapa Escoge Estira Forcejea Grita Habla Inspecciona Jadea Junta Lanza
Lee Llega Llena Lucha Mantiene Mueve Nada Nota Ordena Paga Pasea Patea Pega Pellizca Persigue Pierde Prepara Pone Recoge Recuerda
Rueda Salta Saluda Saca Seca Sienta Siente Sirve Sostiene Susurra Tantea Termina Toca Traga Trepa Usa Vacía Vende Viaja Visita'''.split())
NO = {'Casi', 'Esta', 'Una', 'La', 'Poco', 'Nada', 'Entre', 'Como', 'Pero', 'Sería', 'Parecía', 'Será', 'Garra', 'Espasmo', 'Ate', 'Regular', 'Cuenta'}

def corregir(en, es):
    """en: línea inglesa (sin espacios al borde); es: línea española con su sangría. Devuelve es corregida."""
    # "You <<analtext>> rub..." -> "<<analtext>> frota" (3.ª persona) -> "<<analtext>> frotas"
    m2 = re.match(r'^You (<<\w+text>>) [a-z]+\b', en)
    if m2:
        return re.sub(r'^(\s*(?:[Tt]ú )?)' + re.escape(m2.group(1)) + r' ([a-záéíóúñ]+[aeí])(?=[ ,.])',
                      lambda x: x.group(1).replace('tú ', '').replace('Tú ', '') + m2.group(1) + ' ' + x.group(2) + 's', es, count=1)
    if not re.match(r'^You [a-z]+\b', en): return es
    ind = es[:len(es) - len(es.lstrip())]; s = es.lstrip()
    m = re.match(r'^([A-ZÁÉÍÓÚ][a-záéíóúñ]+)\b', s)
    if not m: return es
    w = m.group(1)
    if w in IRREG: return ind + IRREG[w] + s[len(w):]
    if w in REG and w not in NO and re.search(r'[aeáéíóú]$', w): return ind + w + 's' + s[len(w):]
    return es

#Un string es el valor que se le asigna ala variable como ser el nombre_curso.

nombre_curso = "Python para principiantes"

Descripcion = """
Esta es una cadena de 3 comillas que sirve para poder escribir un texto largo y que 
se pueda leer de una manera mas facil y que no se vea tan amontonado el texto.
"""
# El len() es una funcion que sirve para poder contar la cantidad de caracteres que tiene una cadena de texto y 
# que se puede utilizar para poder saber la cantidad de caracteres que tiene una cadena de texto que en este caso es nombre_curso. 
print (len(nombre_curso))
# Para el uso de los corchete [] sirve para poder acceder al caracter que se encuentra en la posicion que se le indica con el numero que en etste caso es 0 como ser 
# el primero ya que en python comienza siempre desde el 0.
print (nombre_curso[0])
# Esto indica que el nombre del curso va comenzar desde el 0 y que va terminar hasta la letra numero 8 que se le indica.
print (nombre_curso[0:8])
# Al dejarlo vacio del lado de la derecha y indicar que otro lado de la izquierda indica que python comenzara desde la 9 y terminara hasta final del string del que se le esta asignando.
print (nombre_curso[9:])
# Lo mismo sucedera que python al no ver nada en el primer numero lo tomara como 0 y terminara en el 9 que se le esta indicando.
print (nombre_curso[:9])
# Al no indicar nada en los dos lados python tomara el indicio de que va a comenzar desde el inicio del string y va a acabar hasta el ultimo string.
print (nombre_curso[:])

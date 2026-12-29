# Los metodos que existen son las formas que podemos hacer las funciones se escriban de la forma que querequemos .
nombre = "   gato loko"
# NO olvidar poner los parentesis dentro al escribir. y podemos encadenar los metodos que son esta forma 
print (nombre.upper())
# lo que va a pasar es que upper va tomar toda la variable de nombre y lo pasara en mayusculas
print (nombre.lower())
# lo que va a pasar va tomar todo de nombre y lo pasara en minusculas
print (nombre .strip() .capitalize())
# lo que va a tomar es que va a tomar la primera letra y lo pondra en mayuscula.
print (nombre.title())
# lo que va a pasar es que tomara las primeras letras de la frase y los pondra en Mayusculas.
print (nombre.strip())
# lo que va a pasar es que tomara el string con el nombre y quitara los espacios que existe en la variable que es nombre.
print (nombre.lstrip())
print (nombre.rstrip())
# la l sirve para quitar el espacio de la izquierda y la r de la derecha
print (nombre.find("to"))
# sirve para poder encontrar el caracte que queremos buscar dentro con las "" comillas dentro
print (nombre.find("los"))
# Esto pasar si nos da un -1 y indicara que no encontro.
print (nombre.replace("gat", "gatoss"))
# esto sirve para cambiar al que queremos 
print ("gato" in nombre)
# esto es un boleano que nos indicara que lo si es verdad o no
print ("gato" not in nombre)
# esta es la parte contraria al  primero que son boleano.
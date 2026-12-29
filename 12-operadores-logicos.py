# and, or, not
# Cuando usamos el AND debe ser ambos verdaderos para el funcionamiento

gas = False
encender = True
edad = 18

if not gas and (encender or edad > 17):
    print ("Puedes avanzar")

# Podemos encadenar y hacerlo de una forma mas simple para que funcione

edades = 19

if 17 <= edades <= 65:
    print ("puedes nadar en la piscina")
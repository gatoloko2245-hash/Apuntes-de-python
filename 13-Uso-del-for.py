#Para el uso del for es como secuencia
for numero in range(5):
    print (numero)
# igual forma podemos multiplicar muchas veces esta funcion:
# print (numero, numero * hola mundo)

# Pude ser utilizado de igual forma para poder buscar cosas o numero o lo que nosostros queramos buscar:

buscar = 21
for numero in range(20):
    print (numero)
    if numero == buscar:
        print ("Encontrado", buscar)
        break
else:
    print("no encontre el numero buscado :(")

# Un iterenable es lo que esta dentro del range o el Hola_Mundos

for char in "Hola_Mundo":
    print (char)

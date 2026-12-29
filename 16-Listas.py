# En la lista puede aver varias lista la cual se van a mostrar a continuacion
# Una lista se representa con []

numero = [1, 2, 3]
letras = ["a", "b", "c"]
palabras = ["Hola", "gatoloko"]
boleans = [True, False, True, False]
matriz = [[0,1], [1,0]]
mutiplicar = [0] * 10
juntar_listas = numero + letras
rango = list(range(1 , 11))
separar_letras = list("Hola gatoloko")

# Tambien podemos usar las lista a nuestro gusto

mascota = ["lucas", "boby", "gato", "pug"]
print (mascota[0])
print (mascota)
print (mascota [:2])
print (mascota [::2])
print (mascota [-1])
print (mascota [1::2])

# Para iterenar los diccionarios es de esta forma

for indice, mascota in enumerate(mascota):
    print (indice, mascota)

# Para poder desanpaquetar una lista se puede hacer de esta forma.

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9]
primero, segundo, *otros, penultimo, ultimos = numeros
print (segundo, penultimo, otros)

# Esto es otro metodo de usar las lista de poder buscar algo en las lista que tenemos.

plantas = ["arbol", "papaya", "manzana", "naranjas"]

# esto podriamos usar la funcion de index ejemplo : print(plantas.index("manzana")) y de igual forma si existiera un mismo elemento 
# dentro del codigo se puede usar el cound ejemplo : print(plantas.cound(manzana))

# Agregar y eliminar en las lista

fruta = ["arbol", "papaya","arbol" ,"manzana", "naranjas"] # Aqui tenemos mas opciones de las cuales son 
fruta.append("Gatos loko") # Sirve para agregar algo en la lista
fruta.remove("arbol") # Sirve para poder remover lo que queremos de la lista pero solo aplicara el primero que se encuentre
fruta.insert(1, "kiwi") # Sirve para poder cambiar algo que queremos de la lista.
fruta.pop(1) # quita el ultimo elemento agregado.
fruta.clear() # Sirve para poder limpiar la lista.
#del fruta[0] # Sirve para poder borrar el primer elemento que queremos.

# Ordenar una lista

numero = [1, 22, 39, 4, 52, 6, 17, 18, 8]
numero.sort() # Con sort sirve para poder ordenar nuestra lista que estaba desordenada
# numero.sort(reverse=True) Con esto sirve de ordenar al revez nuestra lista
# Con sorted crea una nueva lista sin afectar nuestra lista creada
# numero2 = sorted(numero) y igual forma con lo de reverse poner , reverse = True
# igual forma si queremos ordenar de otra forma podemos usar la funcion lamda que nos da mas posibilidad de usarlo
# fruta.sort(key=lamda el : el[1])
print (numero)




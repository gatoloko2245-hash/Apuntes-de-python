# En parametros opcionales se pude cuando llamaos a una funcion y no se le entregra lo que requiere ejemplo con esto.
# En el error que cometi es que al llamado le estaba reasignando el valor con el = pero que no debe de ir.

def hola(nombre, apellido="loko"):
    print ("Bienvenido")
    print (f"Bienvenido {nombre} {apellido}")

hola("Gato", "loko")
hola("Gato")

# Como tambien podemos pasar argumentos nombrados de una forma facil

hola(apellido="lokos", nombre="Gatos")

# Otra funcion interesante es del xargs

def suma(*numeros):
    resultado = 0
    for numero in numeros:
        resultado += numero
    print (resultado)
suma (9, 9, 9)
suma (19, 18, 17)
suma (2, 2)

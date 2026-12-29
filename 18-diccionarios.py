punto = {"x" : 25, "y" : 50}
# Para poder acceder a esta funciones se debera de poner de esta manera 
print (punto["x"])
print (punto["y"])

# para poder agregar mas llaves se puede hacer de esta forma.

punto["z"] = 35
print (punto)

# Este if sirve por si no encontrara la llave de la que estamos buscando.

if "lala" in punto:
    print("encontre lala" , punto["lala"])

print(punto.get("x"))
print(punto.get("lala", 97))

del punto ["x"]
del (punto["y"])

print(punto)
punto["x"] = 25

for valor in punto:
    print(valor, punto[valor])

for valor in punto.items:
    print(valor)

# Y por ultimo el operador que existe son estos desempaquetar.

punto1 = {"x" : 19, "y" : "hola"}
punto2 = {"y" : 15}

nuevoPunto = {**punto1, "lala" : "hola mundo", **punto2, "z": "mundo"}
print(nuevoPunto)
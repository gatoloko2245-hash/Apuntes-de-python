# Sirve para que la funciones puedan tomar decisiones del if, elif y el else que se lee el if = Si, elif = Sino, else = Ningun de las anteriores.

# Es muy importante poner en un buen orden para que funcione nuestras funciones

edad = input("Ingresa su edad: ")
edad = int()
if edad > 18:
    print ("Puedes ver la pelicula")
elif edad < 10:
    print ("Te falta la edad para ver la pelicula")
else:
    print ("No puedes entrar")
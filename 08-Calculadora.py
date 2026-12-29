# La forma correcta de trabajar es asi poniendo un input para que usuario pueda ingresar los numeros que el necesita

n1 = input("Ingrese un numero")
n2 = input("Ingrese el segundo numero")

# luego indicamos que es un entero y luego ponemos los resultados

n1 = int(n1)
n2 = int(n2)

print ("resultado")

resultado = f"""
El resultado de la calculadora es de {n1} y de {n2} son
"""

print (n1 + n2)
print (n1 - n2)
print (n1 * n2)
print (n1 // n2)


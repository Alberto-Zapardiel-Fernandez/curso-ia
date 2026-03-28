# Version larga - equivalente al for de Java
numeros = [1, 2, 3, 4, 5]
dobles = []

for n in numeros:
    dobles.append(n * 2)

print(dobles)
# List comprehension - hace exactamente lo mismo en una linea
# Formato: [lo_que_quieres   for cada_elemento in la_lista]
dobles_v2 = [n * 2 for n in numeros]
print(dobles_v2)
# Solo los numeros pares multiplicados por dos
# Formato: [resultado   for elemento in lista   if condicion]
pares_dobles = [n * 2 for n in numeros if n % 2 == 0]
print(pares_dobles)
# Convertir lista de nombres a mayusculas
nombres = ["alberto", "maria", "juan"]
mayusculas = [nombre.upper() for nombre in nombres]
print(mayusculas)
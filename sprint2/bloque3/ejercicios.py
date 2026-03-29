import numpy as np

# Ejercicio 1 — Crea dos vectores de 4 elementos cada uno y calcula su producto escalar a mano antes de verificarlo con np.dot.

vector1 = np.array([1, 2, 3, 4])
vector2 = np.array([5, 6, 7, 8])

multiplicacion = vector1 * vector2
escalar = np.sum(multiplicacion)
print(multiplicacion)
print(escalar)

print(np.dot(vector1, vector2))

# Ejercicio 2 — Crea una matriz de 4 filas y 3 columnas con los números del 1 al 12. Extrae con slicing la submatriz de las dos últimas filas y las dos primeras columnas.

matriz = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]])

extraccion = matriz[2:, 0:2]
print(extraccion)

# Ejercicio 3 — Dado este array [3.0, 1.0, 0.5, 0.1] aplica softmax manualmente paso a paso como hicimos antes — sin usar ninguna función de NumPy que lo haga automáticamente, solo np.exp y np.sum.

array = [3.0, 1.0, 0.5, 0.1]

exponencial = np.exp(array)
suma = np.sum(exponencial)
softmax = exponencial / suma

print(exponencial)
print(suma)
print(softmax)

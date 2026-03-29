import numpy as np

# Una matriz es un array de dos dimensiones - filas y columnas
# Como una tabla de base de datos o una hoja de Excel
# En IA representa conjuntos de vectores - por ejemplo
# 3 palabras cada una con 4 caracteristicas
matriz_a = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])

print("Matriz A:")
print(matriz_a)
print("Shape:", matriz_a.shape)
print("Filas:", matriz_a.shape[0])
print("Columnas:", matriz_a.shape[1])
# Multiplicacion de matrices - la operacion central de todo LLM
# NO es elemento a elemento como antes
# Es un proceso especifico que ahora vas a entender

matriz_b = np.array([[1, 2], [3, 4], [5, 6], [7, 8]])

# matriz_a es (3,4) y matriz_b es (4,2)
# el resultado sera (3,2) - ahora entenderas por que
resultado = np.dot(matriz_a, matriz_b)

print("Matriz B shape:", matriz_b.shape)
print("Resultado shape:", resultado.shape)
print("Resultado:")
print(resultado)

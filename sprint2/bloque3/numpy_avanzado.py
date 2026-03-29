import numpy as np

# RESHAPE - cambiar la forma de un array sin cambiar los datos
# En IA constantemente necesitas reorganizar datos entre capas
# Equivalente a reorganizar una lista en una tabla
vector = np.array([1, 2, 3, 4, 5, 6])
print("Vector original:", vector.shape)

# Convertir el vector de 6 elementos en una matriz de 2 filas y 3 columnas
matriz = vector.reshape(2, 3)
print("Reshape a (2,3):")
print(matriz)

# El -1 le dice a NumPy "calcula tu esta dimension"
# Si tengo 6 elementos y quiero 3 columnas, las filas son 6/3 = 2
matriz_auto = vector.reshape(-1, 3)
print("Reshape con -1:", matriz_auto.shape)
# SLICING - extraer partes de un array
# Igual que en Java con arrays pero mas potente
matriz = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])

# Sintaxis: [filas, columnas]
# Los : significan "todo"
print("Fila 0:", matriz[0, :])
print("Columna 1:", matriz[:, 1])
print("Submatriz filas 0-1, columnas 1-3:", matriz[0:2, 1:3])

# BROADCASTING - operaciones entre arrays de distinto tamaño
# NumPy "expande" el mas pequeño automaticamente
# En IA se usa constantemente para normalizar datos
matriz = np.array([[1, 2, 3], [4, 5, 6]])

# Restar la media de cada columna - tipico en preprocesado de datos
media = np.array([2.5, 3.5, 4.5])
normalizada = matriz - media
print("Matriz normalizada:")
print(normalizada)

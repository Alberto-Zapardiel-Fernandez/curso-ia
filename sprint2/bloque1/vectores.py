# sprint2/bloque1/vectores.py
import numpy as np

# Un vector es simplemente una lista de números en una dimension
# En IA representa cosas: una palabra, una imagen, un usuario
# np.array() convierte una lista de Python en un array de NumPy
vector_a = np.array([1, 2, 3])
vector_b = np.array([4, 5, 6])

# Ver el vector y su tipo
print("Vector A:", vector_a)
print("Tipo:", type(vector_a))
print("Forma (shape):", vector_a.shape)
print("Tipo de datos:", vector_a.dtype)
# Operaciones entre vectores - aqui empieza la magia de NumPy
# En Python normal necesitarias un bucle for para esto
# NumPy lo hace elemento a elemento automaticamente
suma = vector_a + vector_b
resta = vector_a - vector_b
multiplicacion = vector_a * vector_b

print("Suma:", suma)
print("Resta:", resta)
print("Multiplicacion elemento a elemento:", multiplicacion)

# Operaciones con un escalar - aplica a todos los elementos
print("Vector A por 2:", vector_a * 2)
print("Vector A al cuadrado:", vector_a**2)

# El producto escalar (dot product) - LA operacion mas importante de la IA
# Multiplica elemento a elemento y luego suma todo
# Resultado: un solo numero, no un vector
producto_escalar = np.dot(vector_a, vector_b)
print("Producto escalar:", producto_escalar)

# Por que importa en IA:
# Mide cuanto se parecen dos vectores en direccion
# Si dos palabras tienen embeddings similares, su dot product sera alto
# Si son completamente distintas, sera cercano a cero

# [accion, romance, comedia] - del 0 al 5
pelicula_a = np.array([5, 1, 0])  # pura accion
pelicula_b = np.array([4, 2, 0])  # accion con algo de romance
pelicula_c = np.array([0, 5, 1])  # romance puro

# Comparamos A con B - deberian parecerse mucho
parecido_ab = np.dot(pelicula_a, pelicula_b)

# Comparamos A con C - deberian parecerse poco
parecido_ac = np.dot(pelicula_a, pelicula_c)

print("Parecido A con B (accion vs accion):", parecido_ab)
print("Parecido A con C (accion vs romance):", parecido_ac)

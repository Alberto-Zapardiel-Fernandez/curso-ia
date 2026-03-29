import numpy as np

# Embeddings de 4 palabras
embeddings = {
    "rey": np.array([0.9, 0.1, 0.8]),
    "reina": np.array([0.8, 0.2, 0.9]),
    "hombre": np.array([0.7, 0.9, 0.1]),
    "mujer": np.array([0.6, 0.8, 0.2]),
}

# Dos consultas
consulta1 = np.array([0.85, 0.15, 0.85])
consulta2 = np.array([0.65, 0.85, 0.15])

# Para cada consulta:
# 1 - calcula el producto escalar con cada palabra
# 2 - aplica softmax a las 4 puntuaciones
# 3 - imprime que palabra gana y con que probabilidad

puntuaciones = []
for palabra, vector in embeddings.items():
    sim = np.dot(consulta1, vector)
    puntuaciones.append(sim)

print(f"Puntuaciones: ", puntuaciones)

puntuaciones2 = []

for palabra, vector in embeddings.items():
    sim = np.dot(consulta2, vector)
    puntuaciones2.append(sim)

print(f"Puntuaciones2: ", puntuaciones2)

softmax1 = np.exp(puntuaciones) / np.sum(np.exp(puntuaciones))
softmax2 = np.exp(puntuaciones2) / np.sum(np.exp(puntuaciones2))

print(softmax1)
print(softmax2)

valor1 = np.argmax(softmax1)
valor2 = np.argmax(softmax2)

palabras = list(embeddings.keys())

print(f"Ganadora 1: ", palabras[valor1])
print(f"Ganadora 2: ", palabras[valor2])

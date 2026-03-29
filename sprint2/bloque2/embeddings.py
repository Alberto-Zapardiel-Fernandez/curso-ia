import numpy as np

# Simulamos embeddings de palabras - en la realidad son vectores
# de 768 o 1536 dimensiones, aqui usamos 3 para poder visualizarlo
# Cada numero representa una caracteristica aprendida del entrenamiento
# No tienen nombre - el modelo los descubre solo
embeddings = {
    "gato": np.array([0.9, 0.1, 0.2]),
    "perro": np.array([0.8, 0.2, 0.1]),
    "coche": np.array([0.1, 0.9, 0.8]),
    "moto": np.array([0.2, 0.8, 0.9]),
}


# Funcion para medir similitud entre dos palabras
# Usamos el producto escalar que ya conoces
def similitud(palabra1, palabra2):
    v1 = embeddings[palabra1]
    v2 = embeddings[palabra2]
    return np.dot(v1, v2)


# Comparamos palabras
print("gato vs perro:", similitud("gato", "perro"))
print("gato vs coche:", similitud("gato", "coche"))
print("coche vs moto:", similitud("coche", "moto"))
# En la realidad, dado un texto de entrada buscamos
# la palabra mas similar en todo el vocabulario
# Esto es exactamente lo que hace un LLM en cada paso
consulta = np.array([0.85, 0.15, 0.15])

print("\nBuscando la palabra mas similar a la consulta...")
for palabra, vector in embeddings.items():
    sim = np.dot(consulta, vector)
    print(f"{palabra}: {sim:.3f}")

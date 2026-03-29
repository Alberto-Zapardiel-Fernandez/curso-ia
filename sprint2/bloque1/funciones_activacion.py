import numpy as np

# Estos son numeros que podria producir una capa de un LLM
# representan la "puntuacion" de cada posible siguiente palabra
# pueden ser cualquier numero - negativos, grandes, lo que sea
puntuaciones = np.array([2.0, 1.0, 0.1])

# Softmax los convierte en probabilidades que suman 1
# Paso 1 - elevar e (2.718) a la potencia de cada numero
# Esto convierte negativos en positivos y amplifica diferencias
exponenciales = np.exp(puntuaciones)
print("Exponenciales:", exponenciales)

# Paso 2 - dividir cada valor por la suma total
# Esto normaliza para que todo sume 1
probabilidades = exponenciales / np.sum(exponenciales)
print("Probabilidades:", probabilidades)
print("Suman:", np.sum(probabilidades))

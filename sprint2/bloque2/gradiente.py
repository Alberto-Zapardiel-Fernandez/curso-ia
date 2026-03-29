import numpy as np

# Problema simple: el modelo tiene que aprender
# que la respuesta correcta a nuestra entrada es siempre 10
# El modelo tiene un solo peso que empieza en un valor aleatorio
# y tiene que aprender a multiplicar la entrada por el valor correcto

# Entrada fija
entrada = 2.0
# Salida que queremos que aprenda
salida_correcta = 10.0

# Peso inicial del modelo - empieza siendo malo
peso = np.random.uniform(-1, 1)
print(f"Peso inicial aleatorio: {peso:.3f}")

# Tasa de aprendizaje - como de grande es cada paso cuesta abajo
# Si es muy grande nos pasamos, si es muy pequeña tardamos mucho
tasa_aprendizaje = 0.12

print("Entrenando el modelo...")
print(f"Objetivo: entrada {entrada} * peso = {salida_correcta}")
print("---")

# Repetimos el proceso de aprendizaje 20 veces
for epoca in range(20):
    # Paso 1 - el modelo hace su prediccion con el peso actual
    prediccion = entrada * peso

    # Paso 2 - calculamos el error (cuanto se ha equivocado)
    # Al cuadrado para que siempre sea positivo y penalizar mas los errores grandes
    error = (prediccion - salida_correcta) ** 2

    # Paso 3 - calculamos el gradiente (la inclinacion de la montana)
    # Esta es la derivada del error respecto al peso - no te preocupes por la formula
    # Solo entiende que nos dice en que direccion ajustar el peso
    gradiente = 2 * entrada * (prediccion - salida_correcta)

    # Paso 4 - ajustamos el peso en la direccion contraria al gradiente
    # Contraria porque queremos bajar, no subir
    peso = peso - tasa_aprendizaje * gradiente

    print(
        f"Epoca {epoca+1}: prediccion={prediccion:.3f}, error={error:.3f}, peso={peso:.3f}"
    )

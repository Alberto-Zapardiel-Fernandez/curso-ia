# Sprint 2 — Matemáticas esenciales para IA

**Duración:** 1 día intensivo  
**Estado:** ✅ Completado

---

## ¿Por qué este sprint existe?

Un LLM es una cadena de operaciones matemáticas. Sin entender vectores y matrices
no puedes entender qué hace un modelo por dentro. Todo lo aprendido aquí aparecerá
con nombre y apellidos en el Sprint 5 cuando veamos la arquitectura Transformer.

---

## Lo que aprendiste

### Bloque 1 — Vectores y matrices

**Vectores** — arrays de números que representan cosas en IA.
Cada palabra, imagen o usuario se convierte en un vector.
En modelos reales tienen 768 o 1536 dimensiones.

**Producto escalar** — la operación más importante de la IA.
Multiplica elemento a elemento y suma todo.
Mide el parecido entre dos vectores — cuanto más alto, más similares.

```python
vector_a = np.array([1, 2, 3])
vector_b = np.array([4, 5, 6])
similitud = np.dot(vector_a, vector_b)  # 32
```

**Matrices** — conjuntos de vectores organizados en filas y columnas.
Los pesos de un LLM son matrices de millones de números.

**Multiplicación de matrices** — cada fila de A hace producto escalar con cada columna de B.
Regla de oro: el número de columnas de A debe coincidir con el número de filas de B.

```python
# (3,4) · (4,2) → válido, resultado (3,2)
# (3,4) · (3,2) → inválido, error
resultado = np.dot(matriz_a, matriz_b)
```

---

### Bloque 2 — Softmax y gradiente descendente

**Softmax** — convierte puntuaciones arbitrarias en probabilidades que suman 1.
Es lo que decide qué palabra genera el modelo en cada paso.

```python
puntuaciones = np.array([2.0, 1.0, 0.1])
exponenciales = np.exp(puntuaciones)
probabilidades = exponenciales / np.sum(exponenciales)
# [0.659, 0.242, 0.098] → suman 1.0
```

**Temperatura** — parámetro que controla cuánto azar introduce el modelo al elegir.
Temperatura baja = conservador. Temperatura alta = creativo.
Lo verás en el Sprint 7 cuando uses las APIs.

**Gradiente descendente** — cómo aprenden los modelos.
El modelo comete un error, calcula la pendiente de ese error,
y ajusta sus pesos un pequeño paso en la dirección correcta.
Repite miles de millones de veces hasta que el error es mínimo.

**Tasa de aprendizaje** — cuánto ajusta el modelo en cada paso.
Demasiado alta: se pasa de largo y el error explota.
Demasiado baja: tarda demasiado en converger.
Encontrar el valor óptimo se llama hyperparameter tuning.

---

### Bloque 3 — Embeddings y NumPy avanzado

**Embeddings** — palabras convertidas en vectores donde la distancia
refleja similaridad semántica. El modelo aprende solo durante el entrenamiento
que "gato" y "perro" aparecen en contextos similares y les asigna vectores parecidos.
Nadie le dice explícitamente que son animales.

```python
# Buscar la palabra más similar a una consulta
for palabra, vector in embeddings.items():
    similitud = np.dot(consulta, vector)
```

Esto es exactamente lo que hace un sistema RAG — convierte tu pregunta
en un vector y busca los fragmentos de texto más similares.

**Reshape** — reorganizar un array sin cambiar los datos.

```python
vector = np.array([1,2,3,4,5,6])
matriz = vector.reshape(2, 3)   # (6,) → (2,3)
auto   = vector.reshape(-1, 3)  # -1 = calcula tú las filas
```

**Slicing** — extraer partes de un array con coordenadas [filas, columnas].

```python
matriz[0, :]     # fila 0, todas las columnas
matriz[:, 1]     # todas las filas, columna 1
matriz[0:2, 1:3] # filas 0-1, columnas 1-2 (fin excluido)
```

**Broadcasting** — operaciones entre arrays de distinto tamaño.
NumPy expande automáticamente el más pequeño.
Se usa para normalizar datos antes de pasarlos a un modelo.

---

## Conceptos clave para no olvidar

| Concepto                   | Qué es                          | Dónde aparece en IA         |
| -------------------------- | ------------------------------- | --------------------------- |
| Vector                     | Array de números en 1D          | Representación de palabras  |
| Producto escalar           | Multiplicar + sumar → un número | Medir similitud semántica   |
| Matriz                     | Array de números en 2D          | Pesos de una red neuronal   |
| Multiplicación de matrices | Producto escalar masivo         | Cada capa de un LLM         |
| Softmax                    | Puntuaciones → probabilidades   | Elegir la siguiente palabra |
| Gradiente descendente      | Ajuste iterativo de pesos       | Entrenamiento de modelos    |
| Embeddings                 | Palabras → vectores             | Base de RAG y Transformers  |
| Shape                      | Dimensiones de un array         | En absolutamente todo       |

---

## Descubrimientos propios

- La tasa de aprendizaje óptima no es siempre la del tutorial.
  Con `0.12` el modelo converge en época 5 en lugar de época 8.
  Eso se llama **hyperparameter tuning** y es trabajo real de AI Engineer.

- Los embeddings no necesitan que alguien le diga al modelo
  qué palabras son similares. Lo deduce solo del contexto durante el entrenamiento.

---

## Archivos del sprint

```
sprint2/
├── bloque1/
│   ├── vectores.py           ← vectores, producto escalar, embeddings básicos
│   └── matrices.py           ← matrices, multiplicación, regla de oro
├── bloque2/
│   ├── funciones_activacion.py  ← softmax paso a paso
│   └── gradiente.py          ← gradiente descendente con peso ajustable
├── bloque3/
│   ├── numpy_avanzado.py     ← reshape, slicing, broadcasting
│   ├── ejercicios.py         ← ejercicios de consolidación
│   └── ejercicio_final.py    ← buscador semántico con embeddings y softmax
└── requirements.txt
```

---

_Siguiente sprint: Machine Learning clásico con scikit-learn_  
_Aquí las matemáticas se vuelven aplicadas — regresión, clasificación, overfitting_

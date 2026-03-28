# 🧠 Curso: De Backend Developer a AI Engineer

> **Alumno:** Alberto — Backend developer Java/Spring Boot  
> **Objetivo:** Entender LLMs por dentro y construir productos reales con IA  
> **Ritmo:** Intensivo — 6+ horas semanales  
> **Coste:** 0 €

---

## 🗺️ Hoja de ruta completa

### FASE 1 — Fundamentos (Semanas 1–4)

| Sprint   | Contenido                                 | Estado        |
| -------- | ----------------------------------------- | ------------- |
| Sprint 1 | Python para developers Java               | ✅ Completado |
| Sprint 2 | Matemáticas esenciales con NumPy          | 🔄 En curso   |
| Sprint 3 | Machine Learning clásico con scikit-learn | ⏳ Pendiente  |
| Sprint 4 | Redes neuronales desde cero + PyTorch     | ⏳ Pendiente  |

### FASE 2 — LLMs y NLP (Semanas 5–10)

| Sprint   | Contenido                                            | Estado       |
| -------- | ---------------------------------------------------- | ------------ |
| Sprint 5 | Arquitectura Transformer — Attention is All You Need | ⏳ Pendiente |
| Sprint 6 | Del Transformer a los LLMs modernos — Hugging Face   | ⏳ Pendiente |
| Sprint 7 | APIs de LLMs en producción — OpenAI, Anthropic       | ⏳ Pendiente |
| Sprint 8 | RAG — Retrieval-Augmented Generation                 | ⏳ Pendiente |

### FASE 3 — Productos y Fine-tuning (Semanas 11–16)

| Sprint       | Contenido                                 | Estado       |
| ------------ | ----------------------------------------- | ------------ |
| Sprint 9     | Agentes autónomos — LangChain, LangGraph  | ⏳ Pendiente |
| Sprint 10    | Fine-tuning — LoRA/QLoRA con Hugging Face | ⏳ Pendiente |
| Sprint 11–12 | Proyecto integrador end-to-end            | ⏳ Pendiente |

---

## ✅ Sprint 1 — Python para developers Java

**Duración:** 1–2 días  
**Objetivo:** Montar el entorno profesional y aprender Python desde la perspectiva de Java

### Lo que aprendiste

**Bloque 1 — Entorno de trabajo**

- Entornos virtuales con `venv` — el equivalente al `pom.xml` de Maven
- Gestión de dependencias con `pip` y `requirements.txt`
- Configuración de VS Code con Black (formateador automático)
- `.gitignore` — qué no subir nunca al repositorio

**Bloque 2 — Python vs Java**

- Variables sin declarar tipo — Python infiere solo
- Listas y diccionarios — `ArrayList` y `HashMap` pero naturales
- Funciones con `def` — sin tipos, con valores por defecto
- Clases con `__init__` y `self` — constructor y `this` de Java
- Sin encapsulación forzada — convención en lugar de compilador
- List comprehensions — el `stream().map().filter()` de Python

**Bloque 3 — Estructura de proyectos**

- Carpetas como módulos con `__init__.py`
- Imports entre archivos — `from bloque3.calculadora import sumar`
- Ejecutar módulos con `python -m` desde la raíz
- `__pycache__` — el `target/` de Python, no se toca ni se sube

**Bloque 4 — Jupyter Notebooks**

- Celdas de código y Markdown — ejecución independiente
- El kernel — las variables viven en memoria entre celdas
- Orden de ejecución — el número `[n]` es el historial real
- Cuándo usar notebook vs archivo `.py`

### Conceptos clave para no olvidar

```bash
# Activar entorno virtual en Git Bash — siempre con source y barras /
source venv/Scripts/activate

# Ejecutar un módulo desde la raíz del proyecto
python -m bloque3.main

# Guardar dependencias actuales
pip freeze > requirements.txt

# Reinstalar todas las dependencias (otro ordenador, otro developer)
pip install -r requirements.txt
```

### Analogías Java → Python

| Java                       | Python                    |
| -------------------------- | ------------------------- |
| `pom.xml` / `build.gradle` | `requirements.txt`        |
| `mvn install`              | `pip install`             |
| `target/`                  | `__pycache__/`            |
| `com.empresa.paquete`      | carpeta con `__init__.py` |
| `ArrayList<String>`        | lista `[]`                |
| `HashMap<String, Object>`  | diccionario `{}`          |
| `this`                     | `self`                    |
| Constructor                | `__init__`                |
| `toString()`               | `__str__`                 |
| `for (String s : lista)`   | `for s in lista`          |
| streams `.map().filter()`  | list comprehensions       |
| `null`                     | `None`                    |
| `true` / `false`           | `True` / `False`          |

---

## 🔄 Sprint 2 — Matemáticas esenciales con NumPy

**Duración estimada:** 2 días  
**Objetivo:** Entender vectores, matrices y operaciones matemáticas que son la base de todos los modelos de IA

### Contenido previsto

- Vectores y matrices con NumPy — qué son y para qué sirven en IA
- Multiplicación de matrices — la operación más importante de los LLMs
- Funciones de activación — ReLU, Sigmoid, Softmax
- Gradiente descendente — cómo aprenden los modelos
- Todo con código NumPy, sin teoría vacía

---

## 🛠️ Stack tecnológico

```
Lenguaje principal:  Python 3.12+
Entorno:             VS Code + venv + Git Bash
Terminal:            Git Bash (barras / siempre, source para activar venv)
Formateador:         Black (format on save)
ML/DL:               NumPy, PyTorch, scikit-learn
LLMs:                Hugging Face Transformers, OpenAI SDK, Anthropic SDK
RAG/Agentes:         LangChain, FAISS o ChromaDB
Secundario:          Java/Spring Boot para integraciones
```

---

## 📁 Estructura del repositorio

```
curso-ia/
├── sprint1/
│   ├── bloque1/          # Primer archivo Python
│   ├── bloque2/          # Python vs Java — sintaxis y tipos
│   ├── bloque3/          # Estructura de proyectos e imports
│   ├── bloque4/          # Jupyter Notebooks
│   ├── venv/             # Entorno virtual — NO se sube a Git
│   ├── requirements.txt  # Dependencias del sprint
│   └── .gitignore
├── sprint2/              # Próximamente
└── README.md             # Este archivo
```

---

## 🧠 Filosofía de aprendizaje

- Explicaciones paso a paso con el **por qué**, no solo el **cómo**
- Analogías con Java/Spring cuando aplique
- Código completo y funcional — nunca fragmentos sin contexto
- Alberto escribe el código a mano — el teclado lo maneja él
- Comentarios en el código en español
- Cada instalación y paso se explica aunque parezca obvio
- Correcciones siempre con razonamiento, nunca solo "está mal"

---

_Actualizado al finalizar cada sprint_

# 🧠 De Backend Developer a AI Engineer

> Proyecto de aprendizaje intensivo y progresivo para pasar del mundo Java/Spring Boot
> al desarrollo real de productos con Inteligencia Artificial.

---

## 🎯 Objetivos (en orden de prioridad)

1. Entender cómo funcionan los LLMs por dentro — arquitectura Transformer, atención, embeddings, entrenamiento
2. Construir productos reales con IA — chatbots, agentes autónomos, sistemas RAG
3. Aprender a fine-tunear modelos propios cuando el conocimiento base lo permita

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

## 🧠 Filosofía de aprendizaje

- Explicaciones paso a paso con el **por qué** siempre presente, no solo el **cómo**
- Analogías con Java/Spring cuando sea útil
- Código completo y funcional — nunca fragmentos sueltos sin contexto
- Alberto escribe el código a mano — el teclado lo maneja él, no se copia y pega
- Comentarios en el código en español
- Cada paso se explica aunque parezca obvio — mejor ver algo conocido que saltarse algo nuevo
- Correcciones siempre con razonamiento, nunca solo "está mal"

---

## 🛠️ Stack tecnológico

| Categoría          | Herramientas                                              |
| ------------------ | --------------------------------------------------------- |
| Lenguaje principal | Python 3.12+                                              |
| Entorno            | VS Code + venv + Git Bash                                 |
| Terminal           | Git Bash — barras `/` siempre, `source` para activar venv |
| Formateador        | Black — format on save                                    |
| ML / DL            | NumPy, PyTorch, scikit-learn                              |
| LLMs               | Hugging Face Transformers, OpenAI SDK, Anthropic SDK      |
| RAG / Agentes      | LangChain, FAISS, ChromaDB                                |
| Integraciones      | Java / Spring Boot                                        |

---

## 📁 Estructura del repositorio

```
curso-ia/
├── README.md              ← Este archivo — visión general del curso
├── sprint1/
│   ├── README.md          ← Resumen y aprendizajes del Sprint 1
│   ├── bloque1/           ← Primer archivo Python
│   ├── bloque2/           ← Python vs Java — sintaxis y tipos
│   ├── bloque3/           ← Estructura de proyectos e imports
│   ├── bloque4/           ← Jupyter Notebooks
│   ├── requirements.txt   ← Dependencias del sprint
│   └── .gitignore
├── sprint2/               ← Matemáticas con NumPy
├── sprint3/               ← ML clásico
└── ...
```

---

## ⚙️ Cómo trabajar en cada sesión

```bash
# 1. Navegar al sprint activo
cd /c/Users/alber/Desktop/curso-ia/sprintX

# 2. Activar el entorno virtual — siempre antes de trabajar
source venv/Scripts/activate

# 3. Verificar que el entorno está activo — debe aparecer (venv) en el prompt
# (venv) alber@Alberto MINGW64 ...

# 4. Al terminar — guardar dependencias si se instaló algo nuevo
pip freeze > requirements.txt
```

---

## 💡 ¿Qué podremos construir al final?

Al completar el curso serás capaz de:

- **Chatbots inteligentes** conectados a APIs de LLMs como Claude o GPT
- **Sistemas RAG** que leen documentos propios y responden preguntas sobre ellos
- **Agentes autónomos** que toman decisiones y usan herramientas externas
- **Modelos fine-tuneados** especializados en un dominio concreto usando LoRA/QLoRA
- **Integraciones Java/Spring Boot** que exponen todo lo anterior como APIs REST

Todo esto con coste 0 € — usando modelos open-source, herramientas gratuitas
y GPU de Google Colab cuando sea necesario.

---

_Proyecto iniciado en marzo 2026 — actualizado al completar cada sprint_

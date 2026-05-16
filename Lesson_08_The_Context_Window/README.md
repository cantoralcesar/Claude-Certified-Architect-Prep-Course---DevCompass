# 📘 Lección 08 — Context Window: Claude’s Working Memory

## 🎯 Objetivo
Comprender cómo funciona la **ventana de contexto** en Claude y simular su comportamiento con código en Python.  
La ventana de contexto define cuántos tokens puede recordar el modelo en una conversación (ejemplo: 200,000 tokens en Sonnet).

---

## 📖 Teoría
- La **ventana de contexto** es la memoria temporal de Claude.  
- Todo lo que entra en el contexto (prompts, historial, resultados de herramientas, documentos) se procesa como si fuera “la mente activa” del modelo.  
- Cuando se supera el límite de tokens, Claude **olvida lo más antiguo** para dar espacio a lo nuevo.  
- Esto obliga a usar estrategias como:
  - **Resumir** información.  
  - **Filtrar** lo irrelevante.  
  - **Dividir** documentos grandes en fragmentos.  

---

## 💻 Proyecto en Python
En el archivo `simulador_context.py` se implementa un **simulador de tokens** que:
1. Cuenta tokens de cada mensaje.  
2. Acumula hasta un límite definido (ejemplo: 2000 tokens).  
3. Elimina los mensajes más antiguos cuando se supera el límite.  

👉 Ejecuta el simulador para ver cómo Claude gestiona su memoria temporal.

---

## 📂 Archivos de la lección
- `README.md` → teoría y explicación.  
- `simulador_context.py` → código Python del simulador.  
- `Lesson_08_Context_Window.ipynb` → notebook de Colab con teoría + práctica interactiva.  

---

## ✅ Conexión con la certificación
Esta lección refuerza un concepto clave del examen:  
- **Tokens y límites de contexto**.  
- Cómo Claude maneja grandes volúmenes de información.  
- Estrategias prácticas para mantener la coherencia en conversaciones largas.  


# Quiz-App
Descripción:
Será una aplicación donde el usuario podrá responder una serie de preguntas de opción múltiple para poner a prueba sus conocimientos

# Justificación del Proyecto
El desarrollo de esta aplicación surge de la necesidad de crear un sistema ágil e intuitivo de autoevaluación académica mediante una interfaz gráfica accesible. Se eligió la metodología *Kanban* debido a la naturaleza colaborativa del equipo, permitiendo estructurar el proyecto en tareas independientes (Issues) que podían desarrollarse de manera incremental sin generar cuellos de botella durante la transición de lógica de consola a GUI.

# User stories:

* Como usuario, quiero iniciar el cuestionario mediante un botón para comenzar a responder las preguntas.

* Como usuario, quiero visualizar una pregunta con cuatro posibles respuestas para seleccionar la que considero correcta.

* Como usuario, quiero seleccionar una respuesta para poder continuar con la siguiente pregunta.

* Como usuario, quiero que las preguntas aparezcan una después de otra hasta finalizar el cuestionario.

* Como usuario, quiero conocer cuántas respuestas contesté correctamente para saber mi desempeño.

* Como usuario, quiero conocer cuánto tiempo tardé en terminar el cuestionario para evaluar mi desempeño.

* Como usuario, quiero recibir un mensaje indicando si aprobé o reprobé para conocer el resultado final.

* Como usuario, quiero poder reiniciar el cuestionario para volver a responder las preguntas


# Metodología:
Enfoque Ágil (Kanban) — Se eligió por ser un proyecto con entregas incrementales, alcance ajustable y adaptable al trabajo distribuido del equipo en pocas sesiones

* Gestión Visual de Tareas:
Implementación de un tablero visual dividido en columnas (To Do, In Progress, Done) para monitorear el flujo de trabajo en tiempo real y evitar la sobrecarga de actividades paralelas.
* Desarrollo Guiado por Historias de Usuario:
Cada funcionalidad de la aplicación fue vinculada directamente a un Issue específico dentro del repositorio, asegurando el cumplimiento directo de los criterios de aceptación.
* Entregas Incrementales y Trazabilidad:
El código evolucionó progresivamente desde un prototipo en consola hasta una arquitectura modular en tkinter, respaldado por el historial de
commits asociados a sus respectivos colaboradores y tareas.

## Arquitectura del Proyecto

```text
 Quiz-App/
 ├── docs/
 │   └── Diagra_Flujo_QuizApp.drawio.png   # Diagrama de flujo del sistema
 ├── quiz.py                               # Código fuente ejecutable de la interfaz gráfica (Tkinter)
 ├── README.md                             # Documentación principal del repositorio
 └── RETROSPECTIVA.md                      # Análisis del trabajo en equipo y lecciones aprendidas
```

# Instrucciones de Ejecución
## 1. Clonar el repositorio
git clone <URL_DE_TU_REPOSITORIO>

## 2. Entrar a la carpeta del proyecto
cd Quiz-App

## 3. Ejecutar la aplicación
python quiz.py

<img width="557" height="887" alt="Diagra_Flujo_QuizApp drawio" src="https://github.com/user-attachments/assets/0449b0b4-33aa-4f02-849b-7a67f2183032" />

## Integrantes:
Ana Fenanda Loera Mendoza - 7ernandit-collab

Kenia Guadalupe Hernándes Torres - aakkadn-beep

Yahir Uriel Medina - yahiruriel123

# Quiz-App
Descripción:
Será una aplicación donde el usuario podrá responder una serie de preguntas de opción múltiple para poner a prueba sus conocimientos

# Justificación
El proyecto Quiz-App se desarrolla con el propósito de crear una aplicación sencilla e interactiva que permita a los usuarios poner a prueba sus conocimientos mediante preguntas de opción múltiple. Se eligió este proyecto porque permite aplicar conocimientos de programación, manejo de interfaces gráficas y lógica de programación.

Además, el proyecto permite trabajar de manera organizada mediante User Stories e Issues en GitHub, facilitando la división de tareas entre los integrantes del equipo. La aplicación también permite implementar diferentes funcionalidades, como el registro de respuestas correctas, el tiempo empleado y el resultado final.

Por medio de este proyecto se busca desarrollar una aplicación funcional y fácil de utilizar, mientras se fortalecen las habilidades de programación y de trabajo colaborativo.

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

* Organización de tareas:
Las funcionalidades del proyecto se dividieron en 8 User Stories, las cuales fueron registradas como Issues en GitHub. Cada historia representa una función que debe cumplir la aplicación.
* Desarrollo incremental:
Cada integrante puede trabajar en las tareas asignadas y posteriormente integrar sus cambios al proyecto. De esta manera, la aplicación se desarrolla poco a poco hasta completar todas las funcionalidades.
* Seguimiento del progreso:
GitHub permite revisar las tareas pendientes, las que se encuentran en desarrollo y las que ya fueron terminadas. Esto facilita conocer el avance del proyecto y detectar las actividades que todavía necesitan trabajo.

# Integrantes: 

Ana Fernanda Loera Mendoza - 7ernandit-collab
Kenia Guadalupe Hernández Torres - aakkadn-beep
Yahir Uriel Leija Medina - yahiruriel123

# Arquitectura del proyecto
Componentes principales:

1. Banco de preguntas
Contiene las preguntas, las cuatro opciones disponibles y la respuesta correcta. Esta información se almacena en una estructura de datos dentro del programa.

2. Lógica del cuestionario
Se encarga de controlar el funcionamiento del cuestionario, incluyendo el cambio entre preguntas, la selección de respuestas, el conteo de respuestas correctas y el cálculo del resultado final.

3. Interfaz gráfica (GUI)
Se desarrolla utilizando Tkinter. Permite mostrar las preguntas, seleccionar respuestas mediante botones, iniciar y reiniciar el cuestionario y visualizar los resultados.

4. Cronómetro y resultados
El programa utiliza la biblioteca time para calcular cuánto tiempo tarda el usuario en completar el cuestionario. Al finalizar, se muestran las respuestas correctas, incorrectas, el tiempo empleado y si el usuario aprobó o reprobó.

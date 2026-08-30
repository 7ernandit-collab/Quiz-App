import time
# Lista de preguntas para el proyecto (Backlog de datos)
# Satisface: Visualizar una pregunta con cuatro posibles respuestas
preguntas = [
    {
        "enunciado": "¿Cuál es la capital de Francia?",
        "opciones": ["A) Madrid", "B) París", "C) Roma", "D) Berlín"],
        "correcta": "B"
    },
    {
        "enunciado": "¿Qué lenguaje de programación estamos usando?",
        "opciones": ["A) Java", "B) Python", "C) C++", "D) JavaScript"],
        "correcta": "B"
    }
]

def ejecutar_quiz():
    score = 0
    
    # Recorremos cada pregunta en el sistema
    for i, p in enumerate(preguntas, 1):
        print(f"\nPregunta {i}: {p['enunciado']}")
        
        # 1. Se muestran las opciones de forma clara
        for opcion in p["opciones"]:
            print(opcion)
            
        # Validar que el usuario seleccione una respuesta para poder continuar
        while True:
            seleccion = input("Tu respuesta (A, B, C o D): ").strip().upper()
            
            # Comprobar que sea una opción válida (No dejar avanzar vacío)
            if seleccion in ["A", "B", "C", "D"]:
                break
            print("❌ Selección inválida. Por favor, elige una opción de la lista.")
            
        # 2. El sistema registra la respuesta seleccionada y evalúa
        if seleccion == p["correcta"]:
            print("✨ ¡Correcto!")
            score += 1
        else:
            print(f"💥 Incorrecto. La respuesta correcta era la {p['correcta']}.")
            
    print(f"\n¡Cuestionario terminado! Tu puntaje final es: {score}/{len(preguntas)}")
    menu_reinicios()

def menu_reinicios():
    print("\n----------------------------------")
    opcion = input("¿Deseas reiniciar el cuestionario? (S/N): ").strip().upper()
    if opcion == "S":
        print("\nReiniciando cuestionario...\n")
        ejecutar_quiz()  # Inicia un nuevo intento desde la pregunta 1 con puntaje en 0
    else:
        print("¡Gracias por participar!")
        
def pantalla_bienvenida():
    print("==================================")
    print("=== BIENVENIDO A QUIZ-APP ===")
    print("==================================")
    input("Presiona ENTER para presionar el botón 'Comenzar' e iniciar...")
    ejecutar_quiz()
    
# Iniciar la aplicación

import time

# Variables
puntuacion = 0
tiempo_inicio = 0
cronometro_activo = False


# Iniciar cuestionario
def iniciar_cuestionario():
    global puntuacion, tiempo_inicio, cronometro_activo

    puntuacion = 0
    tiempo_inicio = time.time()
    cronometro_activo = True


# Comprobar respuesta
def comprobar_respuesta(respuesta_usuario, respuesta_correcta):
    global puntuacion

    if respuesta_usuario.strip().lower() == respuesta_correcta.lower():
        puntuacion += 1


# Finalizar cuestionario
def finalizar_cuestionario(cantidad_preguntas):
    global cronometro_activo

    cronometro_activo = False

    # Calcular tiempo
    tiempo_final = time.time()
    tiempo_empleado = round(tiempo_final - tiempo_inicio, 2)

    # Calcular puntuación necesaria para aprobar
    puntuacion_aprobatoria = cantidad_preguntas // 2 + 1

    # Determinar resultado
    if puntuacion >= puntuacion_aprobatoria:
        resultado = "¡Felicidades! Has aprobado el cuestionario."
    else:
        resultado = "Lo siento, no aprobaste. Sigue practicando."

    return puntuacion, tiempo_empleado, resultado





























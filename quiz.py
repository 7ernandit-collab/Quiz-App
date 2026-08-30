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

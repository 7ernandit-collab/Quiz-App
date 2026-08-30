import time

# Lista de preguntas para el proyecto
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
    # Story #5: Variable para contar aciertos
    puntuacion = 0
    total_preguntas = len(preguntas)
    
    # Story #7: Registro del tiempo de inicio
    tiempo_inicio = time.time()
    
    # Recorremos cada pregunta
    for i, p in enumerate(preguntas, 1):
        print(f"\nPregunta {i}: {p['enunciado']}")
        
        for opcion in p["opciones"]:
            print(opcion)
            
        # Validación de respuesta
        while True:
            seleccion = input("Tu respuesta (A, B, C o D): ").strip().upper()
            if seleccion in ["A", "B", "C", "D"]:
                break
            print("Opción inválida. Intenta de nuevo.")
            
        # Story #5: Incrementar puntaje si es correcta
        if seleccion == p["correcta"]:
            puntuacion += 1

    # Story #7: Cálculo del tiempo total transcurrido
    tiempo_fin = time.time()
    tiempo_total = int(tiempo_fin - tiempo_inicio)
    minutos = tiempo_total // 60
    segundos = tiempo_total % 60

    # Despliegue de Resultados Finales
    print("\n" + "="*30)
    print("      RESULTADOS FINALES      ")
    print("="*30)
    
    # Story #5: Mostrar cantidad de respuestas correctas
    print(f"Respuestas correctas: {puntuacion} / {total_preguntas}")
    
    # Story #7: Mostrar tiempo empleado
    print(f"Tiempo empleado: {minutos:02d}:{segundos:02d}")
    
    # Story #8: Evaluar si aprobó o reprobó (mínimo 60% para aprobar)
    porcentaje = (puntuacion / total_preguntas) * 100
    if porcentaje >= 60:
        print("Estado final: ¡APROBADO! 🎉")
    else:
        print("Estado final: REPROBADO ❌")

if __name__ == "__main__":
    ejecutar_quiz()

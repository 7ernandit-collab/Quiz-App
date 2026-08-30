import time

# Base de datos y funciones de tus compañeros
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
    # ==========================================
    # INICIO DE TUS HISTORIAS DE USUARIO (#5 y #7)
    # ==========================================
    score = 0                             # Story #5: Variable para contar aciertos
    total_preguntas = len(preguntas)
    tiempo_inicio = time.time()           # Story #7: Registro de inicio de tiempo
    # ==========================================

    # Estructura principal creada por tus compañeros (#2, #3 y #4)
    for i, p in enumerate(preguntas, 1):
        print(f"\nPregunta {i}: {p['enunciado']}")
        
        for opcion in p["opciones"]:
            print(opcion)
            
        while True:
            seleccion = input("Tu respuesta (A, B, C o D): ").strip().upper()
            if seleccion in ["A", "B", "C", "D"]:
                break
            print("❌ Selección inválida. Por favor, elige una opción de la lista.")
            
        # Evaluar respuesta e incrementar tu contador (Story #5)
        if seleccion == p["correcta"]:
            print("✨ ¡Correcto!")
            score += 1
        else:
            print(f"💥 Incorrecto. La respuesta correcta era la {p['correcta']}.")

    # ==========================================
    # FINAL DE TUS HISTORIAS DE USUARIO (#5, #7 y #8)
    # ==========================================
    # Story #7: Cálculo del tiempo total
    tiempo_fin = time.time()
    tiempo_total = int(tiempo_fin - tiempo_inicio)
    minutos = tiempo_total // 60
    segundos = tiempo_total % 60

    print("\n==================================")
    print("      RESULTADOS FINALES          ")
    print("==================================")
    
    # Story #5: Despliegue de respuestas correctas
    print(f"Respuestas correctas: {score} / {total_preguntas}")
    
    # Story #7: Despliegue de tiempo transcurrido
    print(f"Tiempo total empleado: {minutos:02d}:{segundos:02d}")
    
    # Story #8: Lógica de aprobación (Mínimo 60% para aprobar)
    porcentaje = (score / total_preguntas) * 100
    if porcentaje >= 60:
        print("Estado final: ¡APROBADO! 🎉")
    else:
        print("Estado final: REPROBADO ❌")
    # ==========================================

    # Función de reinicio de tu compañero (#9)
    menu_reinicios()

def menu_reinicios():
    print("\n----------------------------------")
    opcion = input("¿Deseas reiniciar el cuestionario? (S/N): ").strip().upper()
    if opcion == "S":
        print("\nReiniciando cuestionario...\n")
        ejecutar_quiz()
    else:
        print("¡Gracias por participar!")

def pantalla_bienvenida():
    print("==================================")
    print("=== BIENVENIDO A QUIZ-APP ===")
    print("==================================")
    input("Presiona ENTER para comenzar el cuestionario...")
    ejecutar_quiz()

if __name__ == "__main__":
    pantalla_bienvenida()

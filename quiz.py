import time
# Lista de preguntas para el proyecto (Backlog de datos)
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
            
        # CRITERIO: Validar que el usuario seleccione una respuesta para poder continuar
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

def pantalla_bienvenida():
    print("==================================")
    print("=== BIENVENIDO A QUIZ-APP ===")
    print("==================================")
    input("Presiona ENTER para presionar el botón 'Comenzar' e iniciar...")
    ejecutar_quiz()
    
# Iniciar la aplicación
if __name__ == "__main__":
    pantalla_bienvenida()

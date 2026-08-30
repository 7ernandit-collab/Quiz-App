import time
import tkinter as tk
from tkinter import messagebox

# ---------------------------------------------------------
# BACKLOG DE PREGUNTAS (NUEVO FORMATO)
# ---------------------------------------------------------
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

# ---------------------------------------------------------
# CONFIGURACIÓN DE LA VENTANA PRINCIPAL
# ---------------------------------------------------------
ventana = tk.Tk()
ventana.title("Quiz App")
ventana.geometry("650x500")
ventana.resizable(False, False)

# Variables de control
indice_pregunta = 0
puntuacion = 0
tiempo_inicio = 0.0
cronometro_activo = False

respuesta_seleccionada = tk.StringVar(master=ventana)

# ---------------------------------------------------------
# FUNCIONES Y LÓGICA DE NEGOCIO
# ---------------------------------------------------------

def iniciar_cuestionario():
    global indice_pregunta, puntuacion, tiempo_inicio, cronometro_activo

    indice_pregunta = 0
    puntuacion = 0
    tiempo_inicio = time.time()
    cronometro_activo = True

    # Ocultar pantalla de bienvenida
    etiqueta_bienvenida.pack_forget()
    boton_comenzar.pack_forget()

    # Mostrar componentes del quiz
    etiqueta_numero.pack(pady=10)
    etiqueta_tiempo.pack()
    etiqueta_pregunta.pack(pady=20)

    for boton in botones_respuesta:
        boton.pack(anchor="w", padx=120, pady=5)

    boton_siguiente.pack(pady=20)

    mostrar_pregunta()
    actualizar_cronometro()

def mostrar_pregunta():
    respuesta_seleccionada.set("")
    pregunta_actual = preguntas[indice_pregunta]

    etiqueta_numero.config(text=f"Pregunta {indice_pregunta + 1} de {len(preguntas)}")
    # Se ajusta la clave a 'enunciado'
    etiqueta_pregunta.config(text=pregunta_actual["enunciado"])

    # Ajustar dinámicamente los botones de respuesta
    for i in range(4):
        if i < len(pregunta_actual["opciones"]):
            opcion_texto = pregunta_actual["opciones"][i]
            # Guardamos la letra ('A', 'B', 'C', 'D') extraída del inicio como el valor de la opción
            letra = opcion_texto.split(")")[0].strip()
            
            botones_respuesta[i].config(
                text=opcion_texto,
                value=letra
            )
            botones_respuesta[i].pack(anchor="w", padx=120, pady=5)
        else:
            # Si hay menos de 4 opciones, oculta el botón sobrante
            botones_respuesta[i].pack_forget()

def siguiente_pregunta():
    global indice_pregunta, puntuacion

    if respuesta_seleccionada.get() == "":
        messagebox.showwarning("Respuesta", "Selecciona una respuesta antes de continuar.")
        return

    # Comprobación de respuesta contra la clave 'correcta'
    if respuesta_seleccionada.get() == preguntas[indice_pregunta]["correcta"]:
        puntuacion += 1

    indice_pregunta += 1

    if indice_pregunta < len(preguntas):
        mostrar_pregunta()
    else:
        finalizar_cuestionario()

def actualizar_cronometro():
    if cronometro_activo:
        tiempo_actual = int(time.time() - tiempo_inicio)
        minutos = tiempo_actual // 60
        segundos = tiempo_actual % 60
        etiqueta_tiempo.config(text=f"Tiempo: {minutos:02d}:{segundos:02d}")
        ventana.after(1000, actualizar_cronometro)

def finalizar_cuestionario():
    global cronometro_activo
    cronometro_activo = False

    tiempo_total = int(time.time() - tiempo_inicio)
    minutos = tiempo_total // 60
    segundos = tiempo_total % 60

    incorrectas = len(preguntas) - puntuacion

    # Criterio adaptado: Aprobado si obtiene al menos el 60% de aciertos
    porcentaje = (puntuacion / len(preguntas)) * 100
    if porcentaje >= 60:
        resultado = "¡APROBADO! 🎉"
    else:
        resultado = "REPROBADO ❌"

    for boton in botones_respuesta:
        boton.pack_forget()
    boton_siguiente.pack_forget()

    etiqueta_numero.config(text="Cuestionario terminado")
    etiqueta_pregunta.config(
        text=f"RESULTADO FINAL\n\n"
             f"Respuestas correctas: {puntuacion}/{len(preguntas)}\n"
             f"Respuestas incorrectas: {incorrectas}\n\n"
             f"Tiempo total: {minutos:02d}:{segundos:02d}\n\n"
             f"Estado: {resultado}"
    )

    boton_reiniciar.pack(pady=20)

def reiniciar_cuestionario():
    global indice_pregunta, puntuacion, tiempo_inicio, cronometro_activo

    indice_pregunta = 0
    puntuacion = 0
    tiempo_inicio = time.time()
    cronometro_activo = True

    boton_reiniciar.pack_forget()
    boton_siguiente.pack(pady=20)

    mostrar_pregunta()
    actualizar_cronometro()

# ---------------------------------------------------------
# INTERFAZ GRÁFICA DE USUARIO (GUI)
# ---------------------------------------------------------
titulo = tk.Label(ventana, text="🧠 QUIZ APP", font=("Arial", 24, "bold"))
titulo.pack(pady=20)

etiqueta_bienvenida = tk.Label(
    ventana, 
    text="Pon a prueba tus conocimientos respondiendo preguntas.", 
    font=("Arial", 13)
)
etiqueta_bienvenida.pack(pady=10)

boton_comenzar = tk.Button(
    ventana, 
    text="COMENZAR", 
    font=("Arial", 14, "bold"), 
    command=iniciar_cuestionario
)
boton_comenzar.pack(pady=20)

etiqueta_numero = tk.Label(ventana, text="", font=("Arial", 12, "bold"))
etiqueta_tiempo = tk.Label(ventana, text="Tiempo: 00:00", font=("Arial", 11))
etiqueta_pregunta = tk.Label(ventana, text="", font=("Arial", 14), wraplength=550)

botones_respuesta = []
for i in range(4):
    boton = tk.Radiobutton(
        ventana,
        text="",
        variable=respuesta_seleccionada,
        value="",
        font=("Arial", 12)
    )
    botones_respuesta.append(boton)

boton_siguiente = tk.Button(
    ventana, 
    text="SIGUIENTE", 
    font=("Arial", 12, "bold"), 
    command=siguiente_pregunta
)

boton_reiniciar = tk.Button(
    ventana, 
    text="INTENTAR DE NUEVO", 
    font=("Arial", 12, "bold"), 
    command=reiniciar_cuestionario
)

# ---------------------------------------------------------
# EJECUCIÓN
# ---------------------------------------------------------
if __name__ == "__main__":
    ventana.mainloop()

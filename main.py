accion = 0

def imprimir_menu():
    print("MENÚ ----------------------")
    print("1 - Empezar cuestionario")
    print("2 - Ranking (opcional)")
    print("3 - Salir")
    print("---------------------------")

def mostrar_preguntas(preguntas):  # 👈 ahora recibe las preguntas
    puntuacion = 0
    for pregunta in preguntas:
        print("\n" + pregunta["pregunta"])
        for opcion in pregunta["opciones"]:
            print(opcion)
        while True:
            respuesta = input("Tu respuesta (a, b, c o d): ").lower()
            if respuesta not in ("a", "b", "c", "d"):
                print("❌ Por favor, selecciona una opción válida.")
                continue
            break
        if respuesta == pregunta["respuesta_correcta"]:
            puntuacion += 1
            print(f"✅ Respuesta correcta, llevas {puntuacion} puntos.")
        else:
            print(f"❌ Respuesta incorrecta, llevas {puntuacion} puntos.")
    return puntuacion  # 👈 devuelve la puntuación obtenida

def mostrar_ranking():
    if not ranking:
        print("Todavía no hay jugadores en el ranking.")
    else:
        print("\n🏆 RANKING DE JUGADORES 🏆")
        ranking_ordenado = sorted(ranking, key=lambda x: x["Puntuacion"], reverse=True)
        for persona in ranking_ordenado:
            print(f"El concursante {persona['Nombre']} ha tenido una puntuación de {persona['Puntuacion']} puntos.")

imprimir_menu()
accion = int(input("¿Qué acción quieres realizar? "))

ranking = [
    {"Nombre": "Roger", "Puntuacion": 3},
    {"Nombre": "Pau", "Puntuacion": 2},
    {"Nombre": "David", "Puntuacion": 1}
]

preguntas = [
    {
        "pregunta": "¿Cuál es la capital de Francia?",
        "opciones": ["A. Madrid", "B. Roma", "C. París", "D. Berlín"],
        "respuesta_correcta": "c"
    },
    {
        "pregunta": "¿Cuál es el océano más grande del mundo?",
        "opciones": ["A. Atlántico", "B. Índico", "C. Ártico", "D. Pacífico"],
        "respuesta_correcta": "d"
    },
    {
        "pregunta": "¿Quién pintó la Mona Lisa?",
        "opciones": ["A. Miguel Ángel", "B. Leonardo da Vinci", "C. Picasso", "D. Van Gogh"],
        "respuesta_correcta": "b"
    },
    {
        "pregunta": "¿En qué país se encuentra la Torre de Pisa?",
        "opciones": ["A. Francia", "B. España", "C. Italia", "D. Grecia"],
        "respuesta_correcta": "c"
    },
    {
        "pregunta": "¿Cuál es el metal más ligero?",
        "opciones": ["A. Aluminio", "B. Hierro", "C. Litio", "D. Oro"],
        "respuesta_correcta": "c"
    },
    {
        "pregunta": "¿Qué planeta es conocido como el planeta rojo?",
        "opciones": ["A. Júpiter", "B. Venus", "C. Marte", "D. Saturno"],
        "respuesta_correcta": "c"
    },
    {
        "pregunta": "¿Qué instrumento tiene teclas, cuerdas y martillos?",
        "opciones": ["A. Guitarra", "B. Piano", "C. Violín", "D. Arpa"],
        "respuesta_correcta": "b"
    },
    {
        "pregunta": "¿Quién escribió 'Cien años de soledad'?",
        "opciones": ["A. Pablo Neruda", "B. Julio Cortázar", "C. Gabriel García Márquez", "D. Mario Vargas Llosa"],
        "respuesta_correcta": "c"
    },
    {
        "pregunta": "¿Qué gas respiramos que es esencial para la vida?",
        "opciones": ["A. Hidrógeno", "B. Oxígeno", "C. Nitrógeno", "D. Dióxido de carbono"],
        "respuesta_correcta": "b"
    },
    {
        "pregunta": "¿Cuál es el animal terrestre más rápido?",
        "opciones": ["A. Tigre", "B. Gacela", "C. Guepardo", "D. León"],
        "respuesta_correcta": "c"
    }
]

while accion != 3:
    if accion not in (1, 2, 3):
        print("❌ ACCIÓN NO DISPONIBLE. Selecciona otra del menú.")
        imprimir_menu()
        accion = int(input("¿Qué acción quieres realizar? "))
        continue

    elif accion == 1:
        concursante = input("\n¿Cuál es tu nombre? ")
        puntuacion = mostrar_preguntas(preguntas)

        print(f"\n{concursante}, ¡felicidades por terminar el cuestionario!")
        print(f"Has acertado {puntuacion} de {len(preguntas)} preguntas.")
        porcentaje = puntuacion / len(preguntas) * 100

        if porcentaje >= 70:
            print(f"👏 ¡Eso significa un {porcentaje:.0f}% de acierto! Eres todo un experto.")
            print(" ")
        elif porcentaje >= 50:
            print(f"👍 Eso significa un {porcentaje:.0f}% de acierto. Bastante bien, pero necesitas practicar.")
            print(" ")
        else:
            print(f"😓 Solo un {porcentaje:.0f}% de acierto. Estudia un poco más para la próxima.")
            print(" ")

        ranking.append({"Nombre": concursante, "Puntuacion": puntuacion})
        imprimir_menu()
        accion = int(input("¿Qué acción quieres realizar? "))

    elif accion == 2:
        mostrar_ranking()
        print("\n¿Deseas realizar otra acción?")
        imprimir_menu()
        accion = int(input("¿Qué acción quieres realizar? "))
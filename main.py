
# PROYECTO: JUEGO TRES EN RAYA
# Lenguaje: Python
# Modalidad: Dos jugadores

def mostrar_tablero(tablero):
    print()
    print(" " + tablero[0] + " | " + tablero[1] + " | " + tablero[2])
    print("---+---+---")
    print(" " + tablero[3] + " | " + tablero[4] + " | " + tablero[5])
    print("---+---+---")
    print(" " + tablero[6] + " | " + tablero[7] + " | " + tablero[8])
    print()


def verificar_ganador(tablero, jugador):
    combinaciones = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]

    for combinacion in combinaciones:
        if all(tablero[posicion] == jugador for posicion in combinacion):
            return True

    return False


def jugar():
    tablero = [" " for _ in range(9)]
    jugador = "X"

    while True:
        mostrar_tablero(tablero)

        print("Turno del jugador:", jugador)
        print("Elige una casilla del 1 al 9")

        try:
            casilla = int(input("Tu elección: "))
        except ValueError:
            print("Error: debes ingresar un número.")
            continue

        if casilla < 1 or casilla > 9:
            print("Elige un número entre 1 y 9.")
            continue

        posicion = casilla - 1

        if tablero[posicion] != " ":
            print("Esa casilla ya está ocupada.")
            continue

        tablero[posicion] = jugador

        if verificar_ganador(tablero, jugador):
            mostrar_tablero(tablero)
            print("¡Felicidades! Ganó el jugador", jugador)
            return jugador

        if " " not in tablero:
            mostrar_tablero(tablero)
            print("¡La partida terminó en empate!")
            return None

        if jugador == "X":
            jugador = "O"
        else:
            jugador = "X"


def programa_principal():
    victorias_x = 0
    victorias_o = 0
    empates = 0

    print("================================")
    print("       JUEGO TRES EN RAYA")
    print("================================")

    while True:
        resultado = jugar()

        if resultado == "X":
            victorias_x += 1
        elif resultado == "O":
            victorias_o += 1
        else:
            empates += 1

        print("\n----- MARCADOR -----")
        print("Victorias de X:", victorias_x)
        print("Victorias de O:", victorias_o)
        print("Empates:", empates)

        respuesta = input("\n¿Desean jugar otra partida? (s/n): ").lower()

        if respuesta != "s":
            print("\nGracias por jugar. ¡Hasta pronto!")
            break


programa_principal()

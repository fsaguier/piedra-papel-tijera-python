#Desafio 1 - Piedra, papel o tijera

#Se puede colocar el nombre en la segunda solicitud #listo
#Lo ingresado por el usario sea lower case de tal forma de comparar minúscula con minúscula
#Más de un turno con el bucle while 

nombre1 = input("¿Cómo se llamará el jugador 1?: ")
nombre2 = input("¿Cómo se llamará el jugador 2?: ")

print("¡Hola", nombre1, "! Bienvenido al juego de piedra, papel o tijera!")
print("¡Hola", nombre2, "! Bienvenido al juego de piedra, papel o tijera!")

cant_intentos = 0
cant_intentos_max = 3

while True:   
    print("Turno número", cant_intentos + 1)

    jugador1 = input(nombre1 + ", ¿qué eliges? piedra, papel o tijera: ")
    jugador2 = input(nombre2 + ", ¿qué eliges? piedra, papel o tijera: ")

    if jugador1 == jugador2:
        print("¡Empate!")
    elif (jugador1 == "piedra" and jugador2 == "tijera") or \
         (jugador1 == "papel" and jugador2 == "piedra") or \
         (jugador1 == "tijera" and jugador2 == "papel"):
        print("¡Gana", nombre1, "!")
    else:
        print("¡Gana", nombre2, "!")

    cant_intentos = cant_intentos + 1  

    if cant_intentos == cant_intentos_max:  
        break

print("Fin del juego. Se jugaron", cant_intentos, "turnos.")
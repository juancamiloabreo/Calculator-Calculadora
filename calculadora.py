resultado = 0
opcion = 1

while opcion != 0:
    opcion = int(input("1 para sumar, 2 para restar, 3 para multiplicar, 4 para dividir y 0 para salir: "))

    if opcion == 1:
        numero = int(input("Número: "))
        resultado = resultado + numero
        print("Resultado:", resultado)

    elif opcion == 2:
        numero = int(input("Número: "))
        resultado = resultado - numero
        print("Resultado:", resultado)

    elif opcion == 3:
        int(input("Número: "))
        resultado = resultado * numero
        print("Resultado:", resultado)

    elif opcion == 4:
        numero = int(input("Número: "))

        if numero != 0:
            resultado = resultado / numero
            print("Resultado:", resultado)
        else:
            print("No se puede dividir por 0")

    elif opcion != 0:
        print("Opción invalida")

















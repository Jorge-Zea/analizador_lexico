import re

def analizador_lexico_dfa(cadena):
    estado = 0

    for simbolo in cadena:
        if estado == 0:  # Estado inicial
            if simbolo.isdigit():
                estado = 1
            elif simbolo == '.':
                estado = 4
            else:
                estado = -1

        elif estado == 1:  # Parte entera
            if simbolo.isdigit():
                estado = 1
            elif simbolo == '.':
                estado = 2
            else:
                estado = -1

        elif estado == 2:  # Punto decimal
            if simbolo.isdigit():
                estado = 3
            else:
                estado = -1

        elif estado == 3:  # Parte decimal
            if simbolo.isdigit():
                estado = 3
            else:
                estado = -1

        elif estado == 4:  # Solo punto
            estado = -1  # cualquier cosa después del punto lo invalida

        if estado == -1:
            break

    return estado in [1, 3, 4]


def mostrar_hilera(cadena):
    return " ".join(cadena)


def main():
    print("========================================")
    print(" ANALIZADOR LÉXICO DE DECIMALES SIN SIGNO ")
    print("========================================\n")

    casos_aceptacion = ["7", "2.77", "0.77", "."]
    casos_rechazo = ["7..", "0.7."]

    print(">>> PRUEBAS PREDEFINIDAS <<<\n")

    print("Casos de ACEPTACIÓN:")
    for caso in casos_aceptacion:
        print(f"Entrada: {mostrar_hilera(caso)}")
        resultado = analizador_lexico_dfa(caso)
        print("Salida:", "[ACEPTADA]" if resultado else "[RECHAZADA]", "\n")

    print("Casos de RECHAZO:")
    for caso in casos_rechazo:
        print(f"Entrada: {mostrar_hilera(caso)}")
        resultado = analizador_lexico_dfa(caso)
        print("Salida:", "[ACEPTADA]" if resultado else "[RECHAZADA]", "\n")

    print(">>> MODO INTERACTIVO <<<")
    print("Escribe 'salir' para terminar\n")

    while True:
        entrada = input("Ingresa una cadena: ")

        if entrada.lower() == "salir":
            print("Fin del programa.")
            break

        print("Entrada:", mostrar_hilera(entrada))
        resultado = analizador_lexico_dfa(entrada)

        if resultado:
            print("Salida: CUMPLE la condición [ACEPTADA]\n")
        else:
            print("Salida: NO CUMPLE la condición [RECHAZADA]\n")


if __name__ == "__main__":
    main()
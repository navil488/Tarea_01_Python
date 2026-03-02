def sumar_numeros():
    print("--- Ejercicio 2 ---")
    try:
        n1 = float(input("Introduce el primer número: "))
        n2 = float(input("Introduce el segundo número: "))
        resultado = n1 + n2
        print(f"La suma de {n1} + {n2} es: {resultado}")
    except ValueError:
        print("Error: Por favor introduce solo números.")

sumar_numeros()
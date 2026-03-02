print("--- Ejercicio 4 ---")
# Pedir los números al usuario
entrada = input("Introduce números separados por comas (ej: 3, 6, 9): ")

# Convertir la cadena en una lista de números
lista_numeros = [n.strip() for n in entrada.split(",")]

# Convertir la lista en una tupla
tupla_numeros = tuple(lista_numeros)

print(f"Input: {entrada}")
print(f"Output: List -> {lista_numeros} / Tuple -> {tupla_numeros}")
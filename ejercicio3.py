print("--- Ejercicio 3 ---")
divisibles = [str(i) for i in range(1, 101) if i % 7 == 0]
print("Números divisibles por 7 entre 1 y 100:")
print(", ".join(divisibles))
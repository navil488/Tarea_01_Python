print("--- Ejercicio 5 ---")

# Parte A: Tres caracteres de en medio
def caracteres_medio(cadena):
    if len(cadena) < 3:
        return cadena
    medio = len(cadena) // 2
    return cadena[medio-1 : medio+2]

nombre1 = "JhonDipPeta"
nombre2 = "Jasonay"
print(f"'{nombre1}' -> '{caracteres_medio(nombre1)}'")
print(f"'{nombre2}' -> '{caracteres_medio(nombre2)}'")

print("-" * 20)

# Parte B: Partir lista por la mitad
def partir_lista(lista):
    mitad = len(lista) // 2
    parte1 = lista[:mitad]
    parte2 = lista[mitad:]
    return parte1, parte2

lista_ejemplo = [1, 2, 3, 4, 5, 6]
p1, p2 = partir_lista(lista_ejemplo)
print(f"Lista original {lista_ejemplo} -> {p1}, {p2}")
matriz_2x2 = []

print("Ingrese los valores para la matriz 2x2:")

for i in range(2): 
    fila = []
    for x in range(2): 
        num = int(input(f"Ingrese el numero en posicion [{i}][{x}]: "))
        fila.append(num)
    matriz_2x2.append(fila)

print("Matriz 2x2:")
for fila in matriz_2x2:
    print(fila)


matriz_3x3 = [[1, 2, 3],[4, 5, 6],[7, 8, 9]]

print("Matriz 3x3:")
for fila in matriz_3x3:
    print(fila)

suma = 0
for fila in matriz_3x3:
    for elemento in fila:
        suma += elemento

print("La suma de todos los elementos es:", suma)

numeros = []

for i in range(5):
    num = int(input("Ingrese un numero:"))
    numeros.append(num)

print("Lista completa:", numeros)
print("Numero mayor de la lista:",max(numeros))
print("Numero menor de la lista:",min(numeros))


lista = ["pera", "banana", "manzana"]
(lista.append("uva"))
(lista.remove("banana"))
print (lista)


nume = [1, 2, 3, 4, 5]
invertida = nume[::-1]

print("Lista original:", nume)
print("Lista invertida:", invertida)
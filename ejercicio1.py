p = input("Ingrese una palabra:")
print (p.lower())
print (p.upper())
print (p.capitalize())


frase = input("Ingrese una frase: ")
palabras = frase.split()
print("Cantidad de palabras:", len(palabras))


frase1 = input("Ingrese una frase:")
vocales = "aeiouAEIOU"
resultado = ""

for letra in frase1:
    if letra in vocales:
        resultado += "*"
    else:
        resultado += letra

print(resultado) 

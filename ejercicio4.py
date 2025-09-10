t = (1,6,5,4,66)
print("Tupla completa", t)
print("Primer digito:",t[0])
print("Ultimo digito:",t[4])

notas = [8, 6, 9, 7]
tupla_notas = tuple(notas)
promedio = sum(tupla_notas) / len(tupla_notas)

print("Tupla de notas:", tupla_notas)
print("Promedio de notas:", promedio)

col =('rojo','verde', 'amarillo')
c1, c2, c3 = col

print("Tupla completa",col)
print("Color 1:", c1)
print("Color 2:", c2)
print("Color 3:", c3)
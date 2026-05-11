
nombres = ["carlos", "cristian", "fredy", "valeria", "vsofia"]

for nombre in nombres:
    print(f"nombres: {nombre}")


nombres.remove("fredy")

print(nombres)



notas = []

for i in range(1, 8):
    nota = input(f"ingrese notas {i}: ")
    notas.append(nota)

notas = [float(n) for n in notas]
mayor = max(notas)
menor = min(notas)
print(f"La nota mayor es: {mayor}")
print(f"La nota menor es: {menor}")

promedio = sum(notas) / len(notas)
print("su promedio es:", promedio)





numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

numeros[4] = 99

print(numeros)




edades = []

for i in range(1, 6):
    edad = int(input(f"Ingrese la edad {i}: "))
    edades.append(edad)
    
print([edad for edad in edades if edad >= 18])




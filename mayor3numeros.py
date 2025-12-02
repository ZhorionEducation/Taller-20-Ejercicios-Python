numeros = []

for i in range (3):
    ingresarDatos = int(input("Ingresa los 3 numeros a calcular cual es el mayor: "))
    numeros.append(ingresarDatos)

numeroMayor = max(numeros)

print(f"El numero mayor es: {numeroMayor}")
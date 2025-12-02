numero = int(input("Hasta que numero deseas hacer la suma: "))
suma = 0

for i in range (1, numero+1):
    suma = suma + i
    
print(f"La suma es: {suma}")
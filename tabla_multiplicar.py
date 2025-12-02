numero = int(input("Numero para ver las tablas de ese numero: "))

for i in range(1,11):
    multiplicacion = numero * i
    print (f"La tabla de multiplicacion de {i} x {numero} es {multiplicacion}")
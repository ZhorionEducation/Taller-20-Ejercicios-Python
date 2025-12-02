refrigerio = int(input("Ingresa el monto del regriferio que gastas en un dia: "))
pasajes = int(input("Ingresa el monto de los pasajes que gastas en un dia: "))

refrigerioSemanal = refrigerio * 6 
pasajesSemanal = pasajes * 6 
totalSemanal = refrigerioSemanal + pasajesSemanal

print(f"En refrigerio semanal te gastas: {refrigerioSemanal}")
print(f"En pasajes semanal te gastas: {pasajesSemanal}")
print(f"El total semanal te gastas: {totalSemanal}")

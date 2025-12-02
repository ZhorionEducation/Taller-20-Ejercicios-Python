lunes_refrigerio = float(input("Ingrese el gasto de refrigerio del lunes: "))
lunes_pasajes = float(input("Ingrese el gasto de pasajes del lunes: "))
martes_pasajes = float(input("Ingrese el gasto de pasajes del martes: "))
martes_refrigerio = float(input("Ingrese el gasto de refrigerio del martes: "))
miercoles_refrigerio = float(input("Ingrese el gasto de refrigerio del miércoles: "))
miercoles_pasajes = float(input("Ingrese el gasto de pasajes del miércoles: "))
jueves_pasajes = float(input("Ingrese el gasto de pasajes del jueves: "))
jueves_refrigerio = float(input("Ingrese el gasto de refrigerio del jueves: "))
viernes_refrigerio = float(input("Ingrese el gasto de refrigerio del viernes: "))
viernes_pasajes = float(input("Ingrese el gasto de pasajes del viernes: "))
sabado_refrigerio = float(input("Ingrese el gasto de refrigerio del sábado: "))
sabado_pasajes = float(input("Ingrese el gasto de pasajes del sábado: "))

total_gasto_refrigerio = lunes_refrigerio + martes_refrigerio + miercoles_refrigerio + jueves_refrigerio + viernes_refrigerio + sabado_refrigerio
total_gasto_pasajes = lunes_pasajes + martes_pasajes + miercoles_pasajes + jueves_pasajes + viernes_pasajes + sabado_pasajes
tootal_gasto_semanal = total_gasto_refrigerio + total_gasto_pasajes

print(f"El gasto total en refrigerios de la semana es: {total_gasto_refrigerio}")
print(f"El gasto total en pasajes de la semana es: {total_gasto_pasajes}")
print(f"El gasto total semanal es: {tootal_gasto_semanal}")
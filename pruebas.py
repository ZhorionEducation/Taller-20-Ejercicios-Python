suma = 0
num = int(input("Por favor digite un numero, (digite 0 para finalizar): "))
while num != 0:
    
    #el + es para concatenar cadenas es decir, como de debe sumar la misma variable suma con el valor de num 
    suma += num
    num = int(input("Por favor digite un numero, (digite 0 para finalizar): "))
    
print("La suma total es: ", suma)
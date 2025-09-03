numero = int(input("Ingresa un número entero: "))

n = abs(numero)

contador = 0
if n == 0:
    contador = 1
else:
    while n > 0:
        n = n // 10 
        contador += 1

print("El número tiene", contador, "dígitos.")
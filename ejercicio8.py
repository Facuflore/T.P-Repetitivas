contador_impar=0
contador_par=0
contador_neg=0
Contador_post=0
contador=0
while contador<=100:
    contador+=1
    numero=int(input("Ingrese un numero: "))
    if numero%2==0:
        contador_par+=1
    if numero%2==1:
        contador_impar+=1
    if numero<0:
        contador_neg+=1
    if numero>0:
        Contador_post+=1

print(f"Hay {contador_par} pares")
print(f"Hay {contador_impar} impares")
print(f"Hay {Contador_post} postivos")
print(f"Hay {contador_neg} negativos")
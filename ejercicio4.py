bandera:bool=True
suma:int=0
while bandera:
    numero=int(input("Ingrese un numero o 0 para terminar: "))
    suma+=numero
    if numero ==0:
        bandera=False
print(f"Resultado es de:{suma}")
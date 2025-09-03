import random
contador=5
adivinar=random.randint(1, 100)
bandera=True
while bandera:
   numero=int(input("adivina el numero aleatorio: "))
   print("-------------------------------------")
   if numero==adivinar:
      print(f"Muy bieen adivinaste, lo hiciste en {contador}")
      bandera=False
   if numero>adivinar:
      print("Es más chico, sigue pensando!!")
      contador-=1
      print(f"Te quedan {contador} intentos")
   if numero<adivinar:
      print("Es mas grande, sigue pensando!!!")
      contador-=1
      print(f"Te quedan {contador} intentos")
   if contador==0:
      print("-------------------------------------")
      print("Te quedaste sin intentos, suerte la proxima")
      bandera=False
      print(f"Era el numero {adivinar}")
   print("-------------------------------------")

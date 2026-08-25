#Los dos numeros
numero1 = float(input("Escribe el primer numero: "))
numero2 = float(input("Escribe el segundo numero: "))
numero3 = float(input("Escribe el tercer numero: "))
numero4 = float(input("Escribe el cuarto numero: "))

if numero1 > numero2 > numero3 > numero4:
    print("El primer numero es menor")
elif numero2 > numero1:
    print("El segundo numero es menor")
elif numero3 > numero4:
    print("El tercer numero es mayor")
elif numero4 > numero3:
    print("El cuarto numero es menor")
else:
    print("Los cuatros numeros son iguales")

#Los cambios fueron que añadi dos numeros mas

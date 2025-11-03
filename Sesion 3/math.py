import math

numero1 = 10
numero2 = 3

print("Suma:", numero1 + numero2)
print("Resta:", numero1 - numero2)
print("Multiplicación:", numero1 * numero2)
print("División:", numero1 / numero2)       
print("División entera:", numero1 // numero2)
print("Módulo:", numero1 % numero2)
print("Potencia:", numero1 ** numero2)
print("Raíz cuadrada de numero1:", math.sqrt(numero1))
print()
## Ejercicio Claculadora

print("----------------------------------CALCULADORA-----------------------------------")
print()
n1= input("Número 1: ")
n2= input("Número 2: ")

n1 = int(n1)
n2 = int(n2)

print()
suma = n1 + n2
resta = n1 - n2
multiplicacion = n1 * n2
division = n1 / n2

print("La suma es: " + str(suma))
print("La resta es: " + str(resta))
print("La multiplicación es: " + str(multiplicacion))
print("La división es: " + str(division))

print()

print("-----------------------------------FIN CALCULADORA-------------------------------------------------------")

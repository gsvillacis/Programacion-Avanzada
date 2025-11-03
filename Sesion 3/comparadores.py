print (1 > 0) ##True
print (2 > 3) ##False

print (4 == 4) ##True
print (4 == 5) ##False
print (4 !=5) ##True

print (3 >= 2) ##True
print (2 <= 2) ##True
print (2 == "2") ##False

print()

##Condiciones lógicas

##Ejercicio 1

print("********************************* Ejercicio 1: Condicionales lógicos")

print()

Edad = 37 

if (Edad >= 18):
    print ("Usted es mayor de edad")
else: 
    print("Usted es menor de edad")

print()

##Ejercicio 2

print("********************************* Ejercicio 2: Condicionales lógicos solicitando se ingrese la variable")
print()

Edad = int(input("Por favor, Ingrese su edad: ")) 

print()

if (Edad > 18):
    print ("Usted es mayor de edad")
elif (Edad == 18):
    print ("Usted acaba de cumplir la mayoría de edad")
else: 
    print("Usted es menor de edad")
print()

##Ejercicio 3
print("********************************* Ejercicio 3: Condicionales lógicos While")
print()

numero = 0
while numero <= 10:
    print ("el número es:",numero)
    numero += 1  ## numero = Numero + 1

print()

##Ejercicio 4
print("********************************* Ejercicio 4: Condicionales lógicos While if")
print()

while True:
    edad=int(input("por favor, ingrese su edad: "))
    if (edad > 18):
            print ("Usted es mayor de edad")
    elif (edad == 18):
        print ("Usted acaba de cumplir la mayoría de edad")
    else: 
        print("Usted es menor de edad")
    comando = input("desea continuar? (s/n): ").strip().lower()
    if comando == 'n':
        print("Fin del programa")
        break      
    print() 
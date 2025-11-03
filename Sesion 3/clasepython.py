## Variables de información

Nombre_Docente = "Jorge Alcivar Hurtado Duarte"
Nombres_Estudiante = " Gissela Stefania"
Apellidos_Estudiante = "Villacis Villacis"
Nombre_Materia = "Programacion Avanzada"
Carrera = "Transformacion Digital"

## Encabezado del taller

print("****************************************************************")
print()
print("Docente:", Nombre_Docente)
print("Estudiante:", Nombres_Estudiante + " " + Apellidos_Estudiante)
print("Materia:", Nombre_Materia)  

print("Taller sesion 3 -",Nombre_Materia)
print()
print("****************************************************************")

## Ejercicio 1

print("Ejercicio 1: Número de palabras de la variable Nombres_Estudiante")
print()
print("Estudiante:", Nombres_Estudiante)
print("Número de Palabras:", len(Nombres_Estudiante))
print()

## Ejercicio 2
print("Ejercicio 2: Imprimir la letra que corresponde a la posición 0 y 5 de la variable Nombres_estudiante")
print()
print("Estudiante:", Nombres_Estudiante)
print("Letra que corresponde a la posicion 0:", (Nombres_Estudiante[0]))
print("Letra que corresponde a la posicion 5:", (Nombres_Estudiante[5]))
print()

## Ejercicio 3
print("Ejercicio 3: Unión de las variables Nombre_Materia y Carrera")
print()
print("La materias es" + " " + Nombre_Materia + " " + "de la carrera de" + " "  + Carrera)
print()

## Ejercicio 4
print("Ejercicio 4: Unión de las variables Nombres_Estudiante y Apellidos_Estudiante con la creación de una nueva variable")

Nombre_Completo = Nombres_Estudiante + " " + Apellidos_Estudiante
print(Nombre_Completo)
print()

print()

## Ejercicio 5
print("Ejercicio 5: Transformar la variable nombre completo a mayúsculas, minusculas y tipo titulo")
print()
print(Nombre_Completo.upper())
print(Nombre_Completo.lower())
print(Nombre_Completo.title())
print()

## Ejercicio 6
print("Ejercicio 6: Utilixar la función Strip para eliminar espacios en blanco al inicio y final de la variable Nombre_Completo")
print()
print(Nombre_Completo)
print(Nombre_Completo.strip())
print()

## Ejercicio 7
print("Ejercicio 7: Buscar una palabra en la variable Nombre_Completo")
print()
print(Nombre_Completo)
print("Stefania" in Nombre_Completo)
print()



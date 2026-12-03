print("-----------------------")
print("---------EJERCICIO 1--------------")
# Escribir un programa que almacene as asignaturas dun curso (por exemplo Matemáticas, Física, Química, Historia e Língua) nunha lista,
# pregunte o usuario a nota que sacou en cada asignatura, e despois as mostre por pantalla co mensaxe En <asignatura> sacaches <nota> onde <asignatura> é
# cada unha das asignaturas da lista e <nota> cada unha das correspondentes notas introducidas polo usuario.
def ejercicio1_1():
    # METODO 1 DEL EJERCICIO 1
    asignaturas = ["matematica", "fisica", "quimica", "historia", "lengua"]
    notas = []


    for asignatura in asignaturas:
        nota = float(input(f"Ingrese nota de {asignatura} (1-10.0): "))
        while nota < 0 or nota > 10.0:
            print("Error, vuelva a escribir una nota correcta")
            nota = float(input(f"Ingrese nota de {asignatura} (1-10.0): "))
        notas.append(nota)

    print("--NOTAS--")
    for i in range(len(asignaturas)):

        print(f"En {asignaturas[i]} sacahes {notas[i]:.2f}")


#ejercicio1()
def ejercicio1_2():
    # METODO 2 DEL EJERCICIO 1
    def solicitar_asignaturas(lista_asignaturas):
        asignatura = ""

        while asignatura.upper() != "S":
            asignatura = input("Introducir asignatura a calificar o 'S' para salir: ")

            if asignatura.upper() != "S":
                lista_asignaturas.append([asignatura, None]) # None indica que aún no conocemos la nota, que lo añadiremos  más adelante

        return lista_asignaturas

    def solicitar_notas(lista_notas):
        for elemento in lista_notas:
            print(f"Ingrese nota de {elemento[0]} (0 a 10): ")
            n = float(input())

            while n < 0 or n > 10:
                print("Nota incorrecta. Introduzca una nota entre 0 y 10: ")
                n = float(input())

            elemento[1] = n

        return lista_notas

    def mostrar_asignaturas(lista):
        lista = solicitar_asignaturas(lista)
        lista = solicitar_notas(lista)

        print("-- Lista de notas --")
        for elemento in lista:
            print("La nota de", elemento[0], "es", elemento[1])

    lista_notas_asignaturas = []
    mostrar_asignaturas(lista_notas_asignaturas)

ejercicio1_2()

print("-----------------------")
print("-----------------------")
print("---------EJERCICIO 2--------------")
# Escribir un programa que pregunte o usuario os números gañadores da lotería primitiva, os almacene nunha lista e os muestre por pantalla ordenados de menor a maior.
print("-----------------------")
print("-----------------------")
print("---------EJERCICIO 3--------------")
# Escribir un programa que almacene nunha lista os números do 1 o 10 e os mostre por pantalla en orden inverso separados por comas.
## HIZO ESTE
print("-----------------------")
print("-----------------------")
print("---------EJERCICIO 4--------------")
# Escribir un programa que almacene as asignaturas dun curso (por exemplo Matemáticas, Física, Química, Historia e Língua) nunha lista, pregunte o usuario a nota que sacou en cada asignatura e elimine da lista as asignaturas aprobadas. O fin, o programa debe mostrar por pantalla as asignaturas que o usuario ten que repetir.
## HIZO ESTE
print("-----------------------")
print("-----------------------")
print("---------EJERCICIO 5--------------")
# Escribir un programa que almacene o abecedario nunha lista, e cree outra lista a partir dela, onde non aparezan as letras que ocupen posicións múltiplos de 3, e mostre por pantalla a lista resultante.
print("-----------------------")
print("-----------------------")
print("---------EJERCICIO 6--------------")
# Escribir un programa que pida o usuario unha palabra e mostre por pantalla si é un palíndromo.
print("-----------------------")
print("-----------------------")
print("---------EJERCICIO 7--------------")
# Escribir un programa que pida o usuario unha palabra e mostre por pantalla o número de veces que conten cada vogal.
print("-----------------------")
print("-----------------------")
print("---------EJERCICIO 8--------------")
# Escribir un programa que almacene nunha lista os seguintes prezos, 50, 75, 46, 22, 80, 65, 8, e mostre por pantalla o menor e o maior dos prezos.
## HIZO ESTE
print("-----------------------")
print("-----------------------")
print("---------EJERCICIO 9--------------")
# Escribir un programa que almacene os vectores (1,2,3) e (-1,0,2) en duas listas e mostre por pantalla o seu producto escalar.
print("-----------------------")
print("-----------------------")
print("---------EJERCICIO 10--------------")
# Escribir un programa que almacene as matrices
# a = (1,2,3)                 b = (-1,0)
#     (4,5,6)                    (0,1)
#                                (1,1)
# nunha lista e mostre por pantalla o seu produto.
#
# Nota: Para representar matrices mediante listas usar listas anidadas, representando cada vector fila nunha tupla
print("-----------------------")
print("-----------------------")
print("---------EJERCICIO 11--------------")
# Escribir un programa que pregunte por unha mostra de números, separados por comas, os garde nunha lista e mostre por pantalla a súa media e desviación típica.
print("-----------------------")
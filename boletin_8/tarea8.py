print("--------LISTAS , TUPLAS Y MATRICES---------------")
print("---------EJERCICIO 1--------------")
# Escribir unha función que reciba unha tupla de elementos e indique si se encontran ordeados de menor a maior.
print("-----------------------")
print("-----------------------")
print("---------EJERCICIO 2--------------")
# Escribir unha función que indique si dúas fichas de dominó encaixan. As fichas son recibidas en dúas tuplas, por exemplo: (3,4) e (5,4). A función devolta un booleano co resultado do encaixe.
print("-----------------------")
print("-----------------------")
print("---------EJERCICIO 3--------------")
# Escribir unha función que reciba unha tupla con nomes e para cada nome imprima unha mensaxe ‘Estimado don/dona Nome’
print("-----------------------")
print("-----------------------")
print("---------EJERCICIO 4--------------")
# Escribir unha función que reciba unha tupla con nomes, unha posición de orixe p e unha cantidade n, e imprima a mensaxe anterior (exercicio 3) para os n nomes que se encontran a partires da posición p.
print("-----------------------")
print("-----------------------")
print("---------EJERCICIO 5--------------")
# Modificar as funcións anteriores para que teñan en conta o xénero do destinatario, para iso, deberán recibir unha tupla de tuplas, contendo o nome e o xénero, adaptando a mensaxe con ‘don’ ou ‘dona’ dependendo deste.
print("-----------------------")
print("-----------------------")
print("---------EJERCICIO 6--------------")
# Dada unha lista de números enteiros, escribir unha función que:
# Devolte unha lista con tódolos que sexan primos.
# Devolte o sumatorio e o promedio dos valores.
# Devolte unha lista co factorial de cada un de eses números.
print("-----------------------")
print("-----------------------")
print("---------EJERCICIO 7--------------")
# Dada unha lista de números enteiros e un enteiro k, escribir unha función que:
# Devolte tres listas, unha cos menores, outra cos maiores e outra cos iguais a k.
# Devolte unha lista con aqueles que son múltiplos de k.
print("-----------------------")
print("-----------------------")
print("---------EJERCICIO 8--------------")
# Escribir unha función que reciba unha lista de tuplas (Apelido, Nome, Inicial_segundo_nome) e devolte unha lista de cadeas onde cada unha conteña primeiro o nome, logo a inicial cun punto, e logo o apelido.
print("-----------------------")
print("-----------------------")
print("---------EJERCICIO 9--------------")
# Escribir unha función empaquetar para unha lista, onde empaquetar significa indicar a repetición de valores consecutivos mediante unha tupla (valor, cantidade de repeticións).
# Por exemplo, empaquetar ([1, 1, 1, 3, 5, 1, 1, 3, 3]) debe devoltar [(1, 3) , (3, 1) , (5, 1), (1, 2), (3, 2)].
print("-----------------------")
print("-----------------------")
print("---------EJERCICIO 10--------------")
# Matrices.
# Escribir unha función que reciba dúas matrices e devolte a suma.
# Escribir unha función que reciba dúas matrices e devolte o produto.
print("-----------------------")
print("-----------------------")
print("---------EJERCICIO 11--------------")
# Pregado dun texto. Escribir unha función que reciba un texto e unha lonxitude e devolva unha lista de cadeas de como máximo esa lonxitude. As liñas deben cortarse correctamente nos espazos (sen cortar as palabras).
print("-----------------------")
print("-----------------------")
print("---------EJERCICIO 12--------------")
# Escribir un programa que almacene as asignaturas dun curso (por exemplo Matemáticas, Física, Química, Historia e Língua) nunha lista, pregunte o alummno/a e a nota que sacou en cada asignatura, e despois as mostre por pantalla co mensaxe En <asignatura> sacaches <nota> onde <asignatura> é cada unha das asignaturas da lista e <nota> cada unha das correspondentes notas introducidas polo usuario.
print("-----------------------")
print("-----------------------")
print("---------EJERCICIO 13--------------")
# Escribir un programa que pregunte o usuario os números gañadores da lotería primitiva, os almacene nunha lista e os muestre por pantalla ordenados de menor a maior.
print("-----------------------")
print("-----------------------")
print("---------EJERCICIO 14--------------")
# Escribir un programa que xenere nunha lista os números do 1 o 100, os almecene nunha lista e os mostre por pantalla en orden inverso separados por comas.
print("-----------------------")
print("-----------------------")
print("---------EJERCICIO 15--------------")
# Escribir un programa que xenere nunha lista os números do 1 o 100, os almecene nunha lista e os mostre por pantalla en orden inverso.
print("-----------------------")
print("-----------------------")
print("---------EJERCICIO 16--------------")
# Escribir un programa que almacene as asignaturas dun curso (por exemplo Matemáticas, Física, Química, Historia e Língua) nunha lista, pregunte o usuario a nota que sacou en cada asignatura e elimine da lista as asignaturas aprobadas. O fin, o programa debe mostrar por pantalla as asignaturas que o usuario ten que repetir.
print("-----------------------")
print("-----------------------")
print("---------EJERCICIO 17--------------")
# Escribir un programa que almacene o abecedario nunha lista, e cree outra lista a partir dela, onde non aparezan as letras que ocupen posicións múltiplos de 3, e mostre por pantalla a lista resultante.
print("-----------------------")
print("-----------------------")
print("---------EJERCICIO 18--------------")
# Escribir un programa que almacene nunha lista os seguintes prezos, 50, 75, 46, 22, 80, 65, 8, e mostre por pantalla o menor e o maior dos prezos.
def ejercicio18():
    prezos = [50, 75, 46, 22, 80, 65, 8]

    def prezo_minimo():
        prezo_min = prezos[0]
        for i in range (len(prezos)):
                if prezos[i] < prezo_min:
                    prezo_min = prezos[i]
        return prezo_min


    def prezo_maximo():
        prezo_max = prezos[0]
        for i in range (len(prezos)):
                if prezos[i] > prezo_max:
                    prezo_max = prezos[i]
        return prezo_max


    def mostrar_prezos():

        print((prezo_minimo(), prezo_maximo()))

    mostrar_prezos()


ejercicio18()
print("-----------------------")
print("-----------------------")
print("---------EJERCICIO 19--------------")
# Escribir un programa que almacene os vectores (1,2,3) e (-1,0,2) en duas listas e mostre por pantalla o seu producto escalar.
def ejercicio19():
    def producto_escalar(u, v):
        return u[0] * v[0] + u[1] * v[1] + u[2] * v[2]
    producto_escalar((1,2,3), (-1,0,2))
ejercicio19()
print("-----------------------")
print("-----------------------")
print("---------EJERCICIO 20--------------")
# Escribir un programa que pregunte por unha mostra de números, separados por comas, os garde nunha lista e mostre por pantalla a súa media e desviación típica.
def ejercicio20():
    def mostra_de_numeros(*numeros):
        lista_de_numeros = [*numeros]

        def media():
            suma = 0
            for i in range(len(lista_de_numeros)):
                 suma = lista_de_numeros[i] + suma
            mediesita = suma / len(lista_de_numeros)
            return mediesita
        def desviacion_tipica():
            resta = []
            cuadrados = []
            # resta
            for i in range(len(lista_de_numeros)):
                resta.append(lista_de_numeros[i] - media)

            # cuadrados
            for i in range(len(resta)):
                cuadrados.append(resta[i]**2)

            # media de los cuadrados
            suma = 0
            for i in range(len(cuadrados)):
                suma += cuadrados[i]
            media_cuadrados= suma / len(cuadrados)

            # raiz cuadrada de la media de los cuadrados
            desviacion = media_cuadrados**(1/2)

            return desviacion

        print("La media es: ",media())
        print("La desviación típica es: ",desviacion_tipica())

    mostra_de_numeros(1,2,3,4,5)
#ejercicio20()


def ejercicio20_2():
    def mostra_de_numeros(*numeros):
        lista_de_numeros = [*numeros]
        return lista_de_numeros


    def media(lista_de_numeros):
        suma = 0
        for i in range(len(lista_de_numeros)):
            suma = lista_de_numeros[i] + suma
        mediesita = suma / len(lista_de_numeros)
        return mediesita

    def desviacion_tipica(lista_de_numeros):
        result_media = media(lista_de_numeros)
        resta = []
        cuadrados = []
        # resta
        for i in range(len(lista_de_numeros)):
            resta.append(lista_de_numeros[i] - result_media)

        # cuadrados
        for i in range(len(resta)):
            cuadrados.append(resta[i] ** 2)

        # media de los cuadrados
        suma = 0
        for i in range(len(cuadrados)):
            suma += cuadrados[i]
        media_cuadrados = suma / len(cuadrados)

        # raiz cuadrada de la media de los cuadrados
        desviacion = media_cuadrados ** (1 / 2)

        return desviacion
    def resultado_final(lista_de_numeros):
        resultado_media = media(lista_de_numeros)
        resultado_desviacion = desviacion_tipica(lista_de_numeros)
        print("La media es: ", resultado_media)
        print("La desviación típica es: ", resultado_desviacion)

    lista = mostra_de_numeros(1, 2, 3, 4, 5)
    resultado_final(lista)
#ejercicio20_2()
def ejer():
    tabla= [1,2,3,4,5]
    for i in range(len(tabla)-1,-1,-1):
        print(tabla[i])
ejer()
print("-----------------------")
print("-----------------------")
print("---------EJERCICIO 21--------------")
# Escribir un programa que almacene as matrices nunha lista e mostre por pantalla o seu produto.
# a = (1,2,3)                 b = (-1,0)
#     (4,5,6)                    (0,1)
#                                (1,1)
#
# Nota: Para representar matrices mediante listas usar listas anidadas, representando cada vector fila nunha tupla
print("-----------------------")
#Ejercico 1
'''
def sumar_elements(lista):
    suma = 0
    for elemento in lista:
        suma += elemento
    return suma

lista = [1, 2, 3, 4, 5]
resultado = sumar_elements(lista)
print(f"la suma de los elementos es ¨{resultado}")
'''

#Ejercicio 2
'''
def comptar_vocales(frase):
    vocales = "aeiou"
    comptador = 0
    for letra in frase:
        if letra in vocales:
            comptador += 1
    return comptador 

frase = "hola, Benvendios a la clase de progrmacion!"
nombre_vocales = comptar_vocales(frase)
print(f"Hi ha {nombre_vocales} vocales en la frase")
'''

#ejercicio 3
'''
def trobar_maxim(llista):
    maxim = llista[0]
    for element in llista:
        if element > maxim:
            maxim = element
    return maxim
llista = [1, 2, 3, 4, 5]
valor_maxim = trobar_maxim(llista)
print(f"El valor maxim és: {valor_maxim}")
'''

#Ejercicio 4
'''
def ordenar_llista(llista):
    n = len(llista)
    for i in range(n):
        index_minim = i
        for j in range(i + 1, n):
            if llista[j] < llista[index_minim]:
                index_minim = j
                llista[i], llista[index_minim] = llista[index_minim], llista[i]
        return llista

llista = [64, 25, 12, 22, 11]
llista_ordenada = ordenar_llista(llista)
print(f"La llista ordenada és: {llista_ordenada}")
'''

#Ejercico 5

def es_parell(n):
    if n % 2 == 0:
        return True
    else:
        return False
    
nombre = 7
es_parell_resultat = es_parell(nombre)
print(f"El nombre {nombre} és parell? {es_parell_resultat}")
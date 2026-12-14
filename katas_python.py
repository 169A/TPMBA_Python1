"""
PROYECTO LÓGICA: Katas de Python

Cada kata está resuelta como una función (o clase) independiente.
Al final del archivo, en el bloque `if __name__ == "__main__":`, se prueban todas.

Las katas que piden datos al usuario (8, 11, 31, 38, 39, 41) solo se ejecutan
de forma interactiva si se pone INTERACTIVO = True. Si no, se prueban con
valores fijos para que el script se pueda ejecutar de una vez.
"""

from functools import reduce
import math

INTERACTIVO = False


# ---------------------------------------------------------------------------
# EJERCICIO 1
# Escribe una función que reciba una cadena de texto como parámetro y
# devuelva un diccionario con las frecuencias de cada letra en la cadena.
# Los espacios no deben ser considerados.
# ---------------------------------------------------------------------------
def frecuencia_letras(texto):
    frecuencias = {}
    for caracter in texto:
        if caracter == " ":
            continue  # los espacios no cuentan
        # get() devuelve 0 si la letra todavía no está en el diccionario
        frecuencias[caracter] = frecuencias.get(caracter, 0) + 1
    return frecuencias


# ---------------------------------------------------------------------------
# EJERCICIO 2
# Dada una lista de números, obtén una nueva lista con el doble de cada
# valor. Usa la función map()
# ---------------------------------------------------------------------------
def doblar_lista(numeros):
    return list(map(lambda x: x * 2, numeros))


# ---------------------------------------------------------------------------
# EJERCICIO 3
# Escribe una función que tome una lista de palabras y una palabra objetivo
# como parámetros. La función debe devolver una lista con todas las palabras
# de la lista original que contengan la palabra objetivo.
# ---------------------------------------------------------------------------
def palabras_que_contienen(lista_palabras, objetivo):
    resultado = []
    for palabra in lista_palabras:
        if objetivo in palabra:
            resultado.append(palabra)
    return resultado


# ---------------------------------------------------------------------------
# EJERCICIO 4
# Genera una función que calcule la diferencia entre los valores de dos
# listas. Usa la función map()
# ---------------------------------------------------------------------------
def diferencia_listas(lista1, lista2):
    # map con dos iterables va cogiendo un elemento de cada lista a la vez.
    # Si tienen distinta longitud, se para en la más corta.
    return list(map(lambda a, b: a - b, lista1, lista2))


# ---------------------------------------------------------------------------
# EJERCICIO 5
# Escribe una función que tome una lista de números como parámetro y un
# valor opcional nota_aprobado, que por defecto es 5. La función debe
# calcular la media de los números en la lista y determinar si la media es
# mayor o igual que nota aprobado. Si es así, el estado será "aprobado", de
# lo contrario, será "suspenso". La función debe devolver una tupla que
# contenga la media y el estado.
# ---------------------------------------------------------------------------
def evaluar_notas(notas, nota_aprobado=5):
    media = sum(notas) / len(notas)
    if media >= nota_aprobado:
        estado = "aprobado"
    else:
        estado = "suspenso"
    return (media, estado)


# ---------------------------------------------------------------------------
# EJERCICIO 6
# Escribe una función que calcule el factorial de un número de manera
# recursiva.
# ---------------------------------------------------------------------------
def factorial(n):
    if n < 0:
        raise ValueError("El factorial no está definido para negativos")
    # Caso base: 0! = 1 y 1! = 1. Sin esto la recursión no terminaría nunca.
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# ---------------------------------------------------------------------------
# EJERCICIO 7
# Genera una función que convierta una lista de tuplas a una lista de
# strings. Usa la función map()
# ---------------------------------------------------------------------------
def tuplas_a_strings(lista_tuplas):
    # Cada tupla se convierte en un texto uniendo sus elementos con un espacio.
    # Hay que pasar cada elemento a str porque join solo acepta strings.
    return list(map(lambda t: " ".join(map(str, t)), lista_tuplas))


# ---------------------------------------------------------------------------
# EJERCICIO 8
# Escribe un programa que pida al usuario dos números e intente dividirlos.
# Si el usuario ingresa un valor no numérico o intenta dividir por cero,
# maneja esas excepciones de manera adecuada. Asegúrate de mostrar un
# mensaje indicando si la división fue exitosa o no.
# ---------------------------------------------------------------------------
def dividir(a, b):
    """Recibe dos valores (pueden venir como texto) e intenta dividirlos."""
    try:
        resultado = float(a) / float(b)
    except ValueError:
        print("Error: tienes que introducir valores numéricos.")
        return None
    except ZeroDivisionError:
        print("Error: no se puede dividir entre cero.")
        return None
    else:
        # el else solo se ejecuta si no ha saltado ninguna excepción
        print(f"División realizada con éxito: {a} / {b} = {resultado}")
        return resultado


def dividir_interactivo():
    a = input("Introduce el dividendo: ")
    b = input("Introduce el divisor: ")
    return dividir(a, b)


# ---------------------------------------------------------------------------
# EJERCICIO 9
# Escribe una función que tome una lista de nombres de mascotas como
# parámetro y devuelva una nueva lista excluyendo ciertas mascotas
# prohibidas en España. La lista de mascotas a excluir es ["Mapache",
# "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]. Usa la función filter()
# ---------------------------------------------------------------------------
MASCOTAS_PROHIBIDAS = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]


def mascotas_permitidas(mascotas):
    return list(filter(lambda m: m not in MASCOTAS_PROHIBIDAS, mascotas))


# ---------------------------------------------------------------------------
# EJERCICIO 10
# Escribe una función que reciba una lista de números y calcule su promedio.
# Si la lista está vacía, lanza una excepción personalizada y maneja el
# error adecuadamente.
# ---------------------------------------------------------------------------
class ListaVaciaError(Exception):
    """Se lanza cuando se intenta calcular el promedio de una lista vacía."""
    pass


def promedio_seguro(numeros):
    if len(numeros) == 0:
        raise ListaVaciaError("No se puede calcular el promedio de una lista vacía")
    return sum(numeros) / len(numeros)


def probar_promedio(numeros):
    # Aquí es donde se "maneja" el error: se captura y se avisa al usuario
    try:
        media = promedio_seguro(numeros)
        print(f"El promedio de {numeros} es {media}")
        return media
    except ListaVaciaError as e:
        print(f"Error: {e}")
        return None


# ---------------------------------------------------------------------------
# EJERCICIO 11
# Escribe un programa que pida al usuario que introduzca su edad. Si el
# usuario ingresa un valor no numérico o un valor fuera del rango esperado
# (por ejemplo, menor que 0 o mayor que 120), maneja las excepciones
# adecuadamente.
# ---------------------------------------------------------------------------
def validar_edad(valor):
    try:
        edad = int(valor)
        if edad < 0 or edad > 120:
            # lanzo yo mismo el error para tratarlo igual que un valor no numérico
            raise ValueError("fuera de rango")
    except ValueError as e:
        if str(e) == "fuera de rango":
            print("Error: la edad tiene que estar entre 0 y 120.")
        else:
            print("Error: la edad tiene que ser un número entero.")
        return None
    print(f"Edad registrada: {edad} años")
    return edad


def pedir_edad():
    return validar_edad(input("¿Cuántos años tienes? "))


# ---------------------------------------------------------------------------
# EJERCICIO 12
# Genera una función que al recibir una frase devuelva una lista con la
# longitud de cada palabra. Usa la función map()
# ---------------------------------------------------------------------------
def longitud_palabras(frase):
    return list(map(len, frase.split()))


# ---------------------------------------------------------------------------
# EJERCICIO 13
# Genera una función la cual, para un conjunto de caracteres, devuelva una
# lista de tuplas con cada letra en mayúsculas y minúsculas. Las letras no
# pueden estar repetidas. Usa la función map()
# ---------------------------------------------------------------------------
def letras_mayus_minus(caracteres):
    # Paso todo a minúscula y uso un set para quitar repetidas ("A" y "a" son la misma).
    # sorted() para que el resultado salga siempre en el mismo orden.
    letras_unicas = sorted(set(c.lower() for c in caracteres if c.isalpha()))
    return list(map(lambda l: (l.upper(), l), letras_unicas))


# ---------------------------------------------------------------------------
# EJERCICIO 14
# Crea una función que retorne las palabras de una lista de palabras que
# comience con una letra en especifico. Usa la función filter()
# ---------------------------------------------------------------------------
def palabras_que_empiezan_por(palabras, letra):
    return list(filter(lambda p: p.lower().startswith(letra.lower()), palabras))


# ---------------------------------------------------------------------------
# EJERCICIO 15
# Crea una función lambda que sume 3 a cada número de una lista dada.
# ---------------------------------------------------------------------------
sumar_tres = lambda numeros: list(map(lambda x: x + 3, numeros))


# ---------------------------------------------------------------------------
# EJERCICIO 16
# Escribe una función que tome una cadena de texto y un número entero n como
# parámetros y devuelva una lista de todas las palabras que sean más largas
# que n. Usa la función filter()
# ---------------------------------------------------------------------------
def palabras_mas_largas_que(texto, n):
    return list(filter(lambda p: len(p) > n, texto.split()))


# ---------------------------------------------------------------------------
# EJERCICIO 17
# Crea una función que tome una lista de dígitos y devuelva el número
# correspondiente. Por ejemplo, [5,7,2] corresponde al número quinientos
# setenta y dos (572). Usa la función reduce()
# ---------------------------------------------------------------------------
def digitos_a_numero(digitos):
    # Me costó verlo: en cada paso se "desplaza" lo acumulado una posición
    # a la izquierda (x10) y se suma el siguiente dígito.
    # [5,7,2] -> 5 -> 5*10+7 = 57 -> 57*10+2 = 572
    return reduce(lambda acumulado, d: acumulado * 10 + d, digitos)


# ---------------------------------------------------------------------------
# EJERCICIO 18
# Escribe un programa en Python que cree una lista de diccionarios que
# contenga información de estudiantes (nombre, edad, calificación) y use la
# función filter para extraer a los estudiantes con una calificación mayor o
# igual a 90. Usa la función filter()
# ---------------------------------------------------------------------------
def estudiantes_destacados(estudiantes):
    return list(filter(lambda e: e["calificacion"] >= 90, estudiantes))


# ---------------------------------------------------------------------------
# EJERCICIO 19
# Crea una función lambda que filtre los números impares de una lista dada.
# ---------------------------------------------------------------------------
filtrar_impares = lambda numeros: list(filter(lambda x: x % 2 != 0, numeros))


# ---------------------------------------------------------------------------
# EJERCICIO 20
# Para una lista con elementos tipo integer y string obtén una nueva lista
# sólo con los valores int. Usa la función filter()
# ---------------------------------------------------------------------------
def solo_enteros(lista):
    # type(x) is int en vez de isinstance para no colar los booleanos (True es int)
    return list(filter(lambda x: type(x) is int, lista))


# ---------------------------------------------------------------------------
# EJERCICIO 21
# Crea una función que calcule el cubo de un número dado mediante una
# función lambda
# ---------------------------------------------------------------------------
cubo = lambda x: x ** 3


# ---------------------------------------------------------------------------
# EJERCICIO 22
# Dada una lista numérica, obtén el producto total de los valores de dicha
# lista. Usa la función reduce().
# ---------------------------------------------------------------------------
def producto_total(numeros):
    return reduce(lambda a, b: a * b, numeros)


# ---------------------------------------------------------------------------
# EJERCICIO 23
# Concatena una lista de palabras. Usa la función reduce().
# ---------------------------------------------------------------------------
def concatenar_palabras(palabras):
    return reduce(lambda a, b: a + " " + b, palabras)


# ---------------------------------------------------------------------------
# EJERCICIO 24
# Calcula la diferencia total en los valores de una lista. Usa la función
# reduce().
# ---------------------------------------------------------------------------
def diferencia_total(numeros):
    # [10, 3, 2] -> (10 - 3) - 2 = 5
    return reduce(lambda a, b: a - b, numeros)


# ---------------------------------------------------------------------------
# EJERCICIO 25
# Crea una función que cuente el número de caracteres en una cadena de texto
# dada.
# ---------------------------------------------------------------------------
def contar_caracteres(texto):
    return len(texto)


# ---------------------------------------------------------------------------
# EJERCICIO 26
# Crea una función lambda que calcule el resto de la división entre dos
# números dados.
# ---------------------------------------------------------------------------
resto = lambda a, b: a % b


# ---------------------------------------------------------------------------
# EJERCICIO 27
# Crea una función que calcule el promedio de una lista de números.
# ---------------------------------------------------------------------------
def promedio(numeros):
    if not numeros:
        return 0
    return sum(numeros) / len(numeros)


# ---------------------------------------------------------------------------
# EJERCICIO 28
# Crea una función que busque y devuelva el primer elemento duplicado en una
# lista dada.
# ---------------------------------------------------------------------------
def primer_duplicado(lista):
    vistos = set()
    for elemento in lista:
        # el primero que ya estuviera en "vistos" es el primer duplicado
        if elemento in vistos:
            return elemento
        vistos.add(elemento)
    return None  # no hay duplicados


# ---------------------------------------------------------------------------
# EJERCICIO 29
# Crea una función que convierta una variable en una cadena de texto y
# enmascare todos los caracteres con el carácter '#', excepto los últimos
# cuatro.
# ---------------------------------------------------------------------------
def enmascarar(valor):
    texto = str(valor)
    if len(texto) <= 4:
        return texto
    return "#" * (len(texto) - 4) + texto[-4:]


# ---------------------------------------------------------------------------
# EJERCICIO 30
# Crea una función que determine si dos palabras son anagramas, es decir, si
# están formadas por las mismas letras pero en diferente orden.
# ---------------------------------------------------------------------------
def son_anagramas(palabra1, palabra2):
    p1 = palabra1.lower().replace(" ", "")
    p2 = palabra2.lower().replace(" ", "")
    # Si es exactamente la misma palabra no lo considero anagrama
    # ("en diferente orden" dice el enunciado)
    if p1 == p2:
        return False
    # ordenando las letras, dos anagramas quedan iguales
    return sorted(p1) == sorted(p2)


# ---------------------------------------------------------------------------
# EJERCICIO 31
# Crea una función que solicite al usuario ingresar una lista de nombres y
# luego solicite un nombre para buscar en esa lista. Si el nombre está en la
# lista, se imprime un mensaje indicando que fue encontrado, de lo
# contrario, se lanza una excepción.
# ---------------------------------------------------------------------------
class NombreNoEncontradoError(Exception):
    pass


def buscar_nombre(nombres, buscado):
    if buscado in nombres:
        print(f"'{buscado}' se ha encontrado en la lista.")
        return True
    raise NombreNoEncontradoError(f"'{buscado}' no está en la lista")


def buscar_nombre_interactivo():
    texto = input("Introduce nombres separados por comas: ")
    nombres = [n.strip() for n in texto.split(",") if n.strip()]
    buscado = input("¿Qué nombre quieres buscar? ").strip()
    try:
        buscar_nombre(nombres, buscado)
    except NombreNoEncontradoError as e:
        print(f"Error: {e}")


# ---------------------------------------------------------------------------
# EJERCICIO 32
# Crea una función que tome un nombre completo y una lista de empleados,
# busque el nombre completo en la lista y devuelve el puesto del empleado si
# está en la lista, de lo contrario, devuelve un mensaje indicando que la
# persona no trabaja aquí.
# ---------------------------------------------------------------------------
def buscar_puesto(nombre_completo, empleados):
    for empleado in empleados:
        if empleado["nombre"].lower() == nombre_completo.lower():
            return empleado["puesto"]
    return f"{nombre_completo} no trabaja aquí."


# ---------------------------------------------------------------------------
# EJERCICIO 33
# Crea una función lambda que sume elementos correspondientes de dos listas
# dadas.
# ---------------------------------------------------------------------------
sumar_listas = lambda l1, l2: list(map(lambda a, b: a + b, l1, l2))


# ---------------------------------------------------------------------------
# EJERCICIO 34
# Crea la clase Arbol, define un árbol genérico con un tronco y ramas como
# atributos. Los métodos disponibles son: crecer_tronco, nueva_rama,
# crecer_ramas, quitar_rama e info_arbol. El objetivo es implementar estos
# métodos para manipular la estructura del árbol.
# Código a seguir:
# 1. Inicializar un árbol con un tronco de longitud 1 y una lista vacía de
# ramas.
# 2. Implementar el método crecer_tronco para aumentar la longitud del
# tronco en una unidad.
# 3. Implementar el método nueva_rama para agregar una nueva rama de
# longitud 1 a la lista de ramas.
# 4. Implementar el método crecer_ramas para aumentar en una unidad la
# longitud de todas las ramas existentes.
# 5. Implementar el método quitar_rama para eliminar una rama en una
# posición específica.
# 6. Implementar el método info_arbol para devolver información sobre la
# longitud del tronco, el número de ramas y las longitudes de las mismas.
# Caso de uso:
# 1. Crear un árbol. 2. Hacer crecer el tronco del árbol una unidad. 3.
# Añadir una nueva rama al árbol. 4. Hacer crecer todas las ramas del árbol
# una unidad. 5. Añadir dos nuevas ramas al árbol. 6. Retirar la rama
# situada en la posición 2. 7. Obtener información sobre el árbol.
# ---------------------------------------------------------------------------
class Arbol:
    def __init__(self):
        self.tronco = 1
        self.ramas = []  # cada elemento es la longitud de una rama

    def crecer_tronco(self):
        self.tronco += 1

    def nueva_rama(self):
        self.ramas.append(1)

    def crecer_ramas(self):
        self.ramas = [rama + 1 for rama in self.ramas]

    def quitar_rama(self, posicion):
        # La posición la tomo empezando en 1 (rama 1, rama 2...), que es
        # como lo diría una persona; por eso resto 1 al acceder a la lista.
        if posicion < 1 or posicion > len(self.ramas):
            raise IndexError(f"No existe la rama en la posición {posicion}")
        self.ramas.pop(posicion - 1)

    def info_arbol(self):
        return {
            "longitud_tronco": self.tronco,
            "numero_ramas": len(self.ramas),
            "longitudes_ramas": self.ramas,
        }


# ---------------------------------------------------------------------------
# EJERCICIO 36
# Crea la clase UsuarioBanco, representa a un usuario de un banco con su
# nombre, saldo y si tiene o no cuenta corriente. Proporciona métodos para
# realizar operaciones como retirar dinero, transferir dinero desde otro
# usuario y agregar dinero al saldo.
# Código a seguir:
# 1. Inicializar un usuario con su nombre, saldo y si tiene o no cuenta
# corriente mediante True y False.
# 2. Implementar el método retirar_dinero para retirar dinero del saldo del
# usuario. Lanzará un error en caso de no poder hacerse.
# 3. Implementar el método transferir_dinero para realizar una transferencia
# desde otro usuario al usuario actual. Lanzará un error en caso de no poder
# hacerse.
# 4. Implementar el método agregar_dinero para agregar dinero al saldo del
# usuario.
# Caso de uso:
# 1. Crear dos usuarios: "Alicia" con saldo inicial de 100 y "Bob" con saldo
# inicial de 50, ambos con cuenta corriente. 2. Agregar 20 unidades de saldo
# de "Bob". 3. Hacer una transferencia de 80 unidades desde "Bob" a
# "Alicia". 4. Retirar 50 unidades de saldo a "Alicia".
# (Nota: el enunciado original no incluye ejercicio 35.)
# ---------------------------------------------------------------------------
class UsuarioBanco:
    def __init__(self, nombre, saldo, cuenta_corriente):
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta_corriente = cuenta_corriente  # True o False

    def retirar_dinero(self, cantidad):
        if not self.cuenta_corriente:
            raise ValueError(f"{self.nombre} no tiene cuenta corriente")
        if cantidad <= 0:
            raise ValueError("La cantidad a retirar tiene que ser positiva")
        if cantidad > self.saldo:
            raise ValueError(f"{self.nombre} no tiene saldo suficiente "
                             f"(saldo: {self.saldo}, pide: {cantidad})")
        self.saldo -= cantidad

    def transferir_dinero(self, otro_usuario, cantidad):
        # El dinero sale de "otro_usuario" y entra en self.
        # Reutilizo retirar_dinero para que haga las comprobaciones:
        # si falla, salta el error y no se llega a sumar nada aquí.
        otro_usuario.retirar_dinero(cantidad)
        self.agregar_dinero(cantidad)

    def agregar_dinero(self, cantidad):
        if cantidad <= 0:
            raise ValueError("La cantidad a agregar tiene que ser positiva")
        self.saldo += cantidad

    def __str__(self):
        return f"{self.nombre}: {self.saldo} €"


# ---------------------------------------------------------------------------
# EJERCICIO 37
# Crea una función llamada procesar_texto que procesa un texto según la
# opción especificada: contar_palabras, reemplazar_palabras,
# eliminar_palabra. Estas opciones son otras funciones que tenemos que
# definir primero y llamar dentro de la función procesar_texto.
# Código a seguir:
# 1. Crear una función contar_palabras para contar el número de veces que
# aparece cada palabra en el texto. Tiene que devolver un diccionario.
# 2. Crear una función reemplazar_palabras para remplazar una
# palabra_original del texto por una palabra_nueva. Tiene que devolver el
# texto con el remplazo de palabras.
# 3. Crear una función eliminar_palabra para eliminar una palabra del texto.
# Tiene que devolver el texto con la palabra eliminada.
# 4. Crear la función procesar_texto que tome un texto, una opción (entre
# "contar", "reemplazar", "eliminar") y un número de argumentos variable
# según la opción indicada.
# Caso de uso: Comprueba el funcionamiento completo de la función
# procesar_texto
# ---------------------------------------------------------------------------
def contar_palabras(texto):
    conteo = {}
    for palabra in texto.lower().split():
        palabra = palabra.strip(".,;:¡!¿?")  # quito signos para no contar "hola," y "hola" distinto
        if palabra:
            conteo[palabra] = conteo.get(palabra, 0) + 1
    return conteo


def reemplazar_palabras(texto, palabra_original, palabra_nueva):
    # Lo hago palabra a palabra para no cambiar trozos de otras palabras
    # (con replace, "sol" cambiaría también dentro de "soldado")
    palabras = texto.split()
    resultado = [palabra_nueva if p == palabra_original else p for p in palabras]
    return " ".join(resultado)


def eliminar_palabra(texto, palabra):
    palabras = texto.split()
    return " ".join(p for p in palabras if p != palabra)


def procesar_texto(texto, opcion, *args):
    # *args recoge los argumentos extra, que cambian según la opción:
    # contar -> ninguno, reemplazar -> 2, eliminar -> 1
    if opcion == "contar":
        return contar_palabras(texto)
    elif opcion == "reemplazar":
        if len(args) != 2:
            raise ValueError("'reemplazar' necesita palabra_original y palabra_nueva")
        return reemplazar_palabras(texto, args[0], args[1])
    elif opcion == "eliminar":
        if len(args) != 1:
            raise ValueError("'eliminar' necesita la palabra a eliminar")
        return eliminar_palabra(texto, args[0])
    else:
        raise ValueError(f"Opción no válida: {opcion}")


# ---------------------------------------------------------------------------
# EJERCICIO 38
# Genera un programa que nos diga si es de noche, de día o tarde según la
# hora proporcionada por el usuario.
# ---------------------------------------------------------------------------
def momento_del_dia(hora):
    if hora < 0 or hora > 23:
        return "Hora no válida"
    if 7 <= hora < 14:
        return "Es de día"
    elif 14 <= hora < 21:
        return "Es por la tarde"
    else:
        return "Es de noche"


def momento_del_dia_interactivo():
    try:
        hora = int(input("¿Qué hora es? (0-23): "))
        print(momento_del_dia(hora))
    except ValueError:
        print("Error: introduce una hora en número entero.")


# ---------------------------------------------------------------------------
# EJERCICIO 39
# Escribe un programa que determine qué calificación en texto tiene un
# alumno en base a su calificación numérica. Las reglas de calificación son:
# - 0 - 69 insuficiente
# - 70 - 79 bien
# - 80 - 89 muy bien
# - 90 - 100 excelente
# ---------------------------------------------------------------------------
def calificacion_texto(nota):
    if nota < 0 or nota > 100:
        return "Nota no válida"
    elif nota < 70:
        return "insuficiente"
    elif nota < 80:
        return "bien"
    elif nota < 90:
        return "muy bien"
    else:
        return "excelente"


def calificacion_interactiva():
    try:
        nota = float(input("Introduce la nota (0-100): "))
        print(calificacion_texto(nota))
    except ValueError:
        print("Error: la nota tiene que ser un número.")


# ---------------------------------------------------------------------------
# EJERCICIO 40
# Escribe una función que tome dos parámetros: figura (una cadena que puede
# ser "rectangulo", "circulo" o "triangulo") y datos (una tupla con los
# datos necesarios para calcular el área de la figura).
# ---------------------------------------------------------------------------
def calcular_area(figura, datos):
    figura = figura.lower()
    if figura == "rectangulo":
        base, altura = datos
        return base * altura
    elif figura == "circulo":
        (radio,) = datos  # tupla de un solo elemento
        return math.pi * radio ** 2
    elif figura == "triangulo":
        base, altura = datos
        return base * altura / 2
    else:
        raise ValueError(f"Figura no reconocida: {figura}")


# ---------------------------------------------------------------------------
# EJERCICIO 41
# En este ejercicio, se te pedirá que escribas un programa en Python que
# utilice condicionales para determinar el monto final de una compra en una
# tienda en línea, después de aplicar un descuento. El programa debe hacer
# lo siguiente:
# 1. Solicita al usuario que ingrese el precio original de un artículo.
# 2. Pregunta al usuario si tiene un cupón de descuento (respuesta sí o no).
# 3. Si el usuario responde que sí, solicita que ingrese el valor del cupón
# de descuento.
# 4. Aplica el descuento al precio original del artículo, siempre y cuando
# el valor del cupón sea válido (es decir, mayor a cero). Por ejemplo,
# descuento de 15€.
# 5. Muestra el precio final de la compra, teniendo en cuenta el descuento
# aplicado o sin él.
# 6. Recuerda utilizar estructuras de control de flujo como if, elif y else
# para llevar a cabo estas acciones en tu programa de Python.
# ---------------------------------------------------------------------------
def precio_final(precio, tiene_cupon, valor_cupon=0):
    if tiene_cupon and valor_cupon > 0:
        # el precio no puede quedar negativo si el cupón es mayor que el artículo
        return max(precio - valor_cupon, 0)
    elif tiene_cupon:
        print("El cupón no es válido (tiene que ser mayor que cero).")
        return precio
    else:
        return precio


def compra_interactiva():
    try:
        precio = float(input("Precio original del artículo (€): "))
    except ValueError:
        print("Error: el precio tiene que ser un número.")
        return
    respuesta = input("¿Tienes cupón de descuento? (sí/no): ").strip().lower()
    valor_cupon = 0
    tiene_cupon = respuesta in ("si", "sí", "s")
    if tiene_cupon:
        try:
            valor_cupon = float(input("Valor del cupón (€): "))
        except ValueError:
            print("Valor de cupón no numérico, no se aplica descuento.")
    final = precio_final(precio, tiene_cupon, valor_cupon)
    print(f"Precio final: {final:.2f} €")


# ===========================================================================
# PRUEBAS
# ===========================================================================
if __name__ == "__main__":

    print("1.", frecuencia_letras("hola mundo"))
    print("2.", doblar_lista([1, 2, 3, 4]))
    print("3.", palabras_que_contienen(["casa", "casamiento", "perro", "caseta"], "casa"))
    print("4.", diferencia_listas([10, 20, 30], [1, 2, 3]))
    print("5.", evaluar_notas([4, 6, 7]), evaluar_notas([4, 6, 7], nota_aprobado=7))
    print("6.", factorial(5))
    print("7.", tuplas_a_strings([("a", 1), ("b", 2), ("hola", "mundo")]))

    print("8.")
    if INTERACTIVO:
        dividir_interactivo()
    else:
        dividir("10", "2")
        dividir("10", "abc")
        dividir("10", "0")

    print("9.", mascotas_permitidas(["Perro", "Tigre", "Gato", "Oso", "Hámster"]))

    print("10.")
    probar_promedio([2, 4, 6])
    probar_promedio([])

    print("11.")
    if INTERACTIVO:
        pedir_edad()
    else:
        for valor in ["25", "-3", "150", "veinte"]:
            validar_edad(valor)

    print("12.", longitud_palabras("Esto es un ejemplo"))
    print("13.", letras_mayus_minus("Hola Ana"))
    print("14.", palabras_que_empiezan_por(["manzana", "pera", "melón", "Mango"], "m"))
    print("15.", sumar_tres([1, 2, 3]))
    print("16.", palabras_mas_largas_que("el perro corre por el parque", 3))
    print("17.", digitos_a_numero([5, 7, 2]))

    estudiantes = [
        {"nombre": "Lucía", "edad": 20, "calificacion": 95},
        {"nombre": "Pedro", "edad": 22, "calificacion": 78},
        {"nombre": "Marta", "edad": 21, "calificacion": 90},
    ]
    print("18.", estudiantes_destacados(estudiantes))

    print("19.", filtrar_impares([1, 2, 3, 4, 5, 6]))
    print("20.", solo_enteros([1, "dos", 3, "4", 5.0, True, 6]))
    print("21.", cubo(3))
    print("22.", producto_total([1, 2, 3, 4]))
    print("23.", concatenar_palabras(["Hola", "a", "todos"]))
    print("24.", diferencia_total([10, 3, 2]))
    print("25.", contar_caracteres("Hola mundo"))
    print("26.", resto(10, 3))
    print("27.", promedio([3, 5, 7]))
    print("28.", primer_duplicado([1, 2, 3, 2, 1]), primer_duplicado([1, 2, 3]))
    print("29.", enmascarar(1234567890123456), enmascarar("abc"))
    print("30.", son_anagramas("amor", "Roma"), son_anagramas("hola", "adios"))

    print("31.")
    if INTERACTIVO:
        buscar_nombre_interactivo()
    else:
        nombres = ["Ana", "Luis", "Carmen"]
        buscar_nombre(nombres, "Luis")
        try:
            buscar_nombre(nombres, "Jorge")
        except NombreNoEncontradoError as e:
            print(f"Error: {e}")

    empleados = [
        {"nombre": "Ana García", "puesto": "Analista"},
        {"nombre": "Luis Pérez", "puesto": "Director"},
    ]
    print("32.", buscar_puesto("Luis Pérez", empleados), "|", buscar_puesto("Juan Gómez", empleados))
    print("33.", sumar_listas([1, 2, 3], [4, 5, 6]))

    # 34. Caso de uso del árbol
    arbol = Arbol()            # 1. crear
    arbol.crecer_tronco()      # 2. tronco +1
    arbol.nueva_rama()         # 3. nueva rama
    arbol.crecer_ramas()       # 4. ramas +1
    arbol.nueva_rama()         # 5. dos ramas nuevas
    arbol.nueva_rama()
    arbol.quitar_rama(2)       # 6. quitar la rama de la posición 2
    print("34.", arbol.info_arbol())  # 7. info

    # 36. Caso de uso del banco
    print("36.")
    alicia = UsuarioBanco("Alicia", 100, True)
    bob = UsuarioBanco("Bob", 50, True)
    bob.agregar_dinero(20)                # Bob: 70
    print("   ", alicia, "|", bob)
    try:
        alicia.transferir_dinero(bob, 80)  # Bob solo tiene 70 -> error
    except ValueError as e:
        print(f"    Transferencia fallida: {e}")
    print("   ", alicia, "|", bob)
    alicia.retirar_dinero(50)             # Alicia: 50
    print("   ", alicia, "|", bob)

    # 37. procesar_texto
    texto = "el gato come y el perro mira al gato"
    print("37.", procesar_texto(texto, "contar"))
    print("   ", procesar_texto(texto, "reemplazar", "gato", "loro"))
    print("   ", procesar_texto(texto, "eliminar", "el"))
    try:
        procesar_texto(texto, "traducir")
    except ValueError as e:
        print(f"    Error: {e}")

    print("38.")
    if INTERACTIVO:
        momento_del_dia_interactivo()
    else:
        for h in [9, 17, 23, 25]:
            print(f"    {h}h ->", momento_del_dia(h))

    print("39.")
    if INTERACTIVO:
        calificacion_interactiva()
    else:
        for n in [50, 75, 85, 95]:
            print(f"    {n} ->", calificacion_texto(n))

    print("40.", calcular_area("rectangulo", (4, 5)),
          round(calcular_area("circulo", (2,)), 2),
          calcular_area("triangulo", (6, 3)))

    print("41.")
    if INTERACTIVO:
        compra_interactiva()
    else:
        print("    Con cupón de 15 €:", precio_final(100, True, 15))
        print("    Cupón no válido:", precio_final(100, True, -5))
        print("    Sin cupón:", precio_final(100, False))

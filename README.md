# Proyecto Lógica: Katas de Python

Resolución de las katas del módulo de Python. Todos los ejercicios están en
[`katas_python.py`](katas_python.py) y cada uno lleva encima un comentario con
su enunciado.

## Cómo ejecutarlo

Necesita Python 3.8 o superior y nada más (solo usa la librería estándar:
`functools` y `math`).

```bash
python katas_python.py
```

El script ejecuta todos los ejercicios con datos de ejemplo y muestra el
resultado de cada uno por pantalla.

Los ejercicios que piden datos al usuario (8, 11, 31, 38, 39 y 41) se prueban
con valores fijos para que el script se pueda ejecutar de una vez. Para
introducir los datos a mano, cambia `INTERACTIVO = False` por
`INTERACTIVO = True` al principio del archivo.

## Pasos seguidos

1. **Lectura del enunciado y agrupación de ejercicios.** Separé las katas por
   lo que trabajan: tipos y estructuras de datos (1, 3, 25, 28, 29, 30),
   funciones de orden superior `map` / `filter` / `reduce` y `lambda`
   (2, 4, 7, 9, 12–24, 26, 33), excepciones (8, 10, 11, 31), condicionales
   (38–41) y clases (34, 36).
2. **Una función por kata.** Cada ejercicio es una función o una clase
   independiente, con nombres descriptivos en español. Así se pueden probar
   por separado y reutilizar (por ejemplo, `transferir_dinero` reutiliza
   `retirar_dinero` para hacer las comprobaciones).
3. **Separar la lógica de la entrada por teclado.** En los ejercicios que
   piden datos al usuario, la lógica va en una función que recibe parámetros
   (`dividir`, `validar_edad`, `precio_final`...) y aparte hay una versión
   `..._interactivo` que hace los `input()`. Así la lógica se puede probar
   sin escribir nada a mano.
4. **Gestión de errores.** Uso `try / except / else` para los valores no
   numéricos y la división entre cero. Definí excepciones propias
   (`ListaVaciaError`, `NombreNoEncontradoError`) en los ejercicios 10 y 31.
5. **Programación orientada a objetos.** Las clases `Arbol` y `UsuarioBanco`
   siguen el "código a seguir" del enunciado, y su caso de uso se ejecuta en
   el bloque de pruebas.
6. **Pruebas.** Al final del archivo, dentro de `if __name__ == "__main__":`,
   se ejecuta cada kata con ejemplos, incluidos los casos de error.
7. **Comentarios.** Comenté los pasos menos evidentes (por ejemplo, el
   `reduce` del ejercicio 17 o por qué se usa `type(x) is int` en el 20).

## Decisiones de interpretación

- **Ejercicio 34:** la "posición 2" de `quitar_rama` se cuenta empezando en 1.
- **Ejercicio 35:** el enunciado salta del 34 al 36, así que no hay
  ejercicio 35.
- **Ejercicio 36:** en el caso de uso, Bob tiene 70 cuando tiene que
  transferir 80, así que la transferencia lanza un error y no se mueve
  dinero. Es el comportamiento que pide el enunciado ("lanzará un error en
  caso de no poder hacerse").
- **Ejercicio 30:** una palabra no se considera anagrama de sí misma, porque
  el enunciado habla de "diferente orden".
- **Ejercicio 38:** de 7 a 13 h es de día, de 14 a 20 h es por la tarde y el
  resto de horas es de noche.
- **Ejercicio 41:** si el cupón es mayor que el precio, el precio final es 0
  y no un número negativo.

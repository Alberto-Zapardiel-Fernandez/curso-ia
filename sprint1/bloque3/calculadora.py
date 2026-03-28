# bloque3/calculadora.py
# Este archivo actua como un modulo - contiene funciones reutilizables
# Es equivalente a una clase de utilidades en Java, tipo MathUtils.java


def sumar(a, b):
    return a + b


def restar(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


def dividir(a, b):
    # Comprobamos que no se divide por cero
    if b == 0:
        return "Error: no se puede dividir por cero"
    return a / b

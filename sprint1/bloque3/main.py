# bloque3/main.py
# Importamos funciones especificas del modulo calculadora
# Equivalente a: import com.curso.bloque3.Calculadora en Java

from bloque3.calculadora import sumar, dividir

# Usamos las funciones importadas
resultado_suma = sumar(10, 5)
resultado_division = dividir(10, 0)

print("Suma:", resultado_suma)
print("Division:", resultado_division)

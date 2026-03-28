# Sin return - equivalente a void en Java
# Hace algo pero no devuelve ningún valor
def saludar(nombre):
    print("Hola, " + nombre)

saludar("Alberto")

# Con return - devuelve un valor al que la llama
# No declaramos el tipo, Python lo infiere
def sumar(a, b):
    resultado = a + b
    return resultado

total = sumar(10, 5)
print(total)

# Si no pasas idioma, usa "español" por defecto
def saludar_idioma(nombre, idioma="español"):
    if idioma == "español":
        print("Hola, " + nombre)
    else:
        print("Hello, " + nombre)

saludar_idioma("Alberto")              # usa el valor por defecto
saludar_idioma("Alberto", "ingles")    # sobreescribe el valor por defecto
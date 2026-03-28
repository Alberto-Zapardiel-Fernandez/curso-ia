# Las clases en Python no tienen public/private/protected
# Todo es accesible por defecto
class Usuario:

    # __init__ es el constructor - equivalente a public Usuario() en Java
    # self es equivalente a this en Java - siempre es el primer parámetro
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    # Método normal - self siempre primer parámetro, aunque no lo pases al llamarlo
    def saludar(self):
        print("Hola, soy " + self.nombre)

    # Equivalente a toString() en Java
    def __str__(self):
        return "Usuario: " + self.nombre + ", Edad: " + str(self.edad)


# Crear instancias - sin la palabra new, Python no la necesita
usuario1 = Usuario("Alberto", 29)
usuario2 = Usuario("Maria", 25)

# Llamar métodos - igual que Java
usuario1.saludar()
usuario2.saludar()

# Acceder a atributos directamente - no hay getters obligatorios
print(usuario1.nombre)
usuario1.nombre = 'Juan'
# __str__ se llama automáticamente al hacer print del objeto
print(usuario1)
# Convencion de "privado" en Python - el guion bajo es una señal
# para otros developers de "no toques esto directamente"
# pero Python NO lo impide, es solo un aviso
usuario1._datos_internos = "sensible"
print(usuario1._datos_internos)  # funciona igual, Python no lo bloquea
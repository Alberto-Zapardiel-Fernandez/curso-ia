class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def __str__(self):
        return "Producto: " + self.nombre + ", Precio: " + str(self.precio)


linterna = Producto("linterna", 25)
foco = Producto("foco", 11)
peine = Producto("peine", 5)

productos = [linterna, foco, peine]

precioMayor10 = [n.nombre for n in productos if n.precio > 10]
print(precioMayor10)

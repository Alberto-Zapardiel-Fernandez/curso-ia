# Lista - equivalente al ArrayList de Java
# Los corchetes [] definen la lista, las comas separan elementos
nombres = ["Alberto", "Maria", "Juan"]

# Acceder a elementos - igual que Java, índice desde 0
print(nombres[0])   # imprime Alberto
print(nombres[1])   # imprime Maria

# Añadir un elemento al final - equivalente a .add() en Java
nombres.append("Carlos")
print(nombres)

# Longitud de la lista - equivalente a .size() en Java
print(len(nombres))

# Diccionario - equivalente al HashMap<String, Object> de Java
# Las llaves {} definen el diccionario
# Formato: "clave": valor
usuario = {
    "nombre": "Alberto",
    "edad": 29,
    "activo": True
}

# Acceder a un valor por su clave - equivalente a .get() en Java
print(usuario["nombre"])
print(usuario["edad"])

# Añadir una clave nueva - en Java sería .put()
usuario["email"] = "alberto@gmail.com"
print(usuario)
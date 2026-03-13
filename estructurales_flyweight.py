class TipoEstrella:
    def __init__(self, color, categoria):
        self.color = color
        self.categoria = categoria

    def mostrar(self, x, y, nombre):
        print(f"Estrella {nombre} en ({x},{y}) - Color: {self.color}, Categoría: {self.categoria}")


class FabricaEstrellas:
    _tipos = {}

    @classmethod
    def obtener_tipo(cls, color, categoria):
        clave = (color, categoria)
        if clave not in cls._tipos:
            cls._tipos[clave] = TipoEstrella(color, categoria)
        return cls._tipos[clave]


class Estrella:
    def __init__(self, x, y, nombre, tipo):
        self.x = x
        self.y = y
        self.nombre = nombre
        self.tipo = tipo

    def mostrar(self):
        self.tipo.mostrar(self.x, self.y, self.nombre)


tipo_roja = FabricaEstrellas.obtener_tipo("Rojo", "Gigante")
tipo_azul = FabricaEstrellas.obtener_tipo("Azul", "Enana")

e1 = Estrella(10, 20, "Aldebarán", tipo_roja)
e2 = Estrella(15, 25, "Betelgeuse", tipo_roja)
e3 = Estrella(40, 50, "Rigel", tipo_azul)

e1.mostrar()
e2.mostrar()
e3.mostrar()

print("Tipos compartidos creados:", len(FabricaEstrellas._tipos))
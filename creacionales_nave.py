import copy

class Nave:
    def __init__(self, nombre, velocidad, escudo, armas):
        self.nombre = nombre
        self.velocidad = velocidad
        self.escudo = escudo
        self.armas = armas

    def clonar(self):
        return copy.deepcopy(self)

    def mostrar(self):
        print("Nave:", self.nombre)
        print("Velocidad:", self.velocidad)
        print("Escudo:", self.escudo)
        print("Armas:", self.armas)
        print("-" * 30)


nave_base = Nave(
    "Exploradora",
    500,
    300,
    ["laser básico"]
)

nave_combate = nave_base.clonar()
nave_combate.nombre = "Nave de Combate"
nave_combate.armas.append("misiles")

nave_rapida = nave_base.clonar()
nave_rapida.nombre = "Nave Rápida"
nave_rapida.velocidad = 800

nave_base.mostrar()
nave_combate.mostrar()
nave_rapida.mostrar()
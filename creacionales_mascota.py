class MascotaAgua:
    def sonido(self):
        return "Glub Glub alienígena"

class MascotaFuego:
    def sonido(self):
        return "Fuuu fuego alienígena"


class FabricaAgua:
    def crear_mascota(self):
        return MascotaAgua()


class FabricaFuego:
    def crear_mascota(self):
        return MascotaFuego()


f1 = FabricaAgua()
m1 = f1.crear_mascota()
print(m1.sonido())

f2 = FabricaFuego()
m2 = f2.crear_mascota()
print(m2.sonido())
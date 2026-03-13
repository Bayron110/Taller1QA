from abc import ABC, abstractmethod

class Mediador(ABC):
    @abstractmethod
    def enviar(self, mensaje, drone):
        pass


class TorreControl(Mediador):
    def __init__(self):
        self.drones = []

    def registrar(self, drone):
        self.drones.append(drone)

    def enviar(self, mensaje, drone_emisor):
        for drone in self.drones:
            if drone != drone_emisor:
                drone.recibir(mensaje)


class Drone:
    def __init__(self, nombre, mediador):
        self.nombre = nombre
        self.mediador = mediador

    def enviar(self, mensaje):
        print(f"{self.nombre} envía: {mensaje}")
        self.mediador.enviar(mensaje, self)

    def recibir(self, mensaje):
        print(f"{self.nombre} recibe: {mensaje}")


torre = TorreControl()

d1 = Drone("Drone A", torre)
d2 = Drone("Drone B", torre)
d3 = Drone("Drone C", torre)

torre.registrar(d1)
torre.registrar(d2)
torre.registrar(d3)

d1.enviar("Zona segura identificada")
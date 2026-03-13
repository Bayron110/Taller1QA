class Impresora3DReal:
    def imprimir(self, objeto):
        print(f"Imprimiendo objeto 3D: {objeto}")


class ProxyImpresora3D:
    def __init__(self, usuario, creditos):
        self.usuario = usuario
        self.creditos = creditos
        self.impresora = Impresora3DReal()

    def imprimir(self, objeto):
        if self.creditos >= 10:
            print(f"{self.usuario} tiene suficientes créditos")
            self.impresora.imprimir(objeto)
        else:
            print(f"{self.usuario} no tiene créditos suficientes para imprimir")


p1 = ProxyImpresora3D("Luis", 5)
p2 = ProxyImpresora3D("Maria", 15)

p1.imprimir("Engranaje")
p2.imprimir("Prototipo de dron")
class MementoADN:
    def __init__(self, estado):
        self.estado = estado


class EditorADN:
    def __init__(self):
        self.secuencia = ""

    def escribir(self, fragmento):
        self.secuencia += fragmento

    def guardar(self):
        return MementoADN(self.secuencia)

    def restaurar(self, memento):
        self.secuencia = memento.estado

    def mostrar(self):
        print("Secuencia actual:", self.secuencia)


class Historial:
    def __init__(self):
        self.estados = []

    def agregar_memento(self, memento):
        self.estados.append(memento)

    def deshacer(self):
        if self.estados:
            return self.estados.pop()
        return None


editor = EditorADN()
historial = Historial()

editor.escribir("ATCG")
historial.agregar_memento(editor.guardar())

editor.escribir("GGTA")
historial.agregar_memento(editor.guardar())

editor.escribir("CCAA")
editor.mostrar()

ultimo_estado = historial.deshacer()
editor.restaurar(ultimo_estado)
editor.mostrar()
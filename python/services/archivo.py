from models.capa import Capa


class Archivo:
    def __init__(self, nombre="mediciones.txt"):
        self.nombre = nombre

    def guardar(self, lista):
        with open(self.nombre, "w", encoding="utf-8") as f:
            f.write("profundidad,voltaje,corriente\n")
            for m in lista:
                f.write(f"{m.profundidad},{m.voltaje},{m.corriente}\n")

    def cargar(self):
        lista = []
        try:
            with open(self.nombre, "r", encoding="utf-8") as f:
                for linea in f.readlines()[1:]:
                    p, v, i = linea.strip().split(",")
                    lista.append(Capa(float(p), float(v), float(i)))
        except FileNotFoundError:
            pass
        return lista
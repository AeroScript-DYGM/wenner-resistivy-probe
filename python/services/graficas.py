import matplotlib.pyplot as plt


class Graficas:
    def __init__(self, lista):
        self.lista = sorted(lista)

    def registro(self):                  # 1: resistividad vs profundidad
        fig, ax = plt.subplots(figsize=(5, 6))
        x = [m.calcular() for m in self.lista]
        y = [m.profundidad for m in self.lista]
        ax.plot(x, y, color="gray")
        ax.scatter(x, y, c=[m.color() for m in self.lista], s=70, zorder=3)
        ax.set_xscale("log")
        ax.invert_yaxis()
        ax.set(title="Registro del pozo", xlabel="Resistividad (ohm·m)", ylabel="Profundidad (cm)")
        ax.grid(True)
        return fig

    def voltaje_corriente(self):         # 2: V vs I
        fig, ax = plt.subplots()
        ax.scatter([m.corriente * 1000 for m in self.lista],
                   [m.voltaje for m in self.lista],
                   c=[m.color() for m in self.lista], s=70)
        ax.set(title="Voltaje M-N vs corriente A-B", xlabel="Corriente (mA)", ylabel="Voltaje (V)")
        ax.grid(True)
        return fig

    def promedios(self):                 # 3: promedio por capa
        nombres, valores, colores = [], [], []
        for m in self.lista:
            if m.tipo() not in nombres:
                nombres.append(m.tipo())
                colores.append(m.color())
        for nombre in nombres:
            grupo = [m for m in self.lista if m.tipo() == nombre]
            valores.append(sum(grupo) / len(grupo))
        fig, ax = plt.subplots()
        ax.bar(nombres, valores, color=colores)
        ax.set(title="Resistividad promedio por capa", ylabel="ohm·m")
        return fig

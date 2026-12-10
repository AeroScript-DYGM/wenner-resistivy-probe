import matplotlib.pyplot as plt


class Graficas:
    def __init__(self, lista):
        self.lista = sorted(lista)

    def registro(self):                  # 1: resistividad por muestra
        fig, ax = plt.subplots()
        x = [m.muestra for m in self.lista]
        y = [m.calcular() for m in self.lista]
        ax.plot(x, y, color="gray")
        ax.scatter(x, y, c=[m.color() for m in self.lista], s=60, zorder=3)
        ax.axhline(sum(self.lista) / len(self.lista), color="red", linestyle="--")
        ax.set(title="Resistividad por muestra", xlabel="Muestra", ylabel="Resistividad (ohm·m)")
        ax.grid(True)
        return fig

    def voltaje_corriente(self):         # 2: dV vs I
        fig, ax = plt.subplots()
        ax.scatter([m.corriente_ma for m in self.lista],
                   [m.delta_v for m in self.lista],
                   c=[m.color() for m in self.lista], s=60)
        ax.set(title="Voltaje M-N vs corriente", xlabel="Corriente (mA)", ylabel="Voltaje (V)")
        ax.grid(True)
        return fig

    def promedios(self):                 # 3: promedio por tipo de suelo
        nombres, colores, valores = [], [], []
        for m in self.lista:
            if m.tipo() not in nombres:
                nombres.append(m.tipo())
                colores.append(m.color())
        for nombre in nombres:
            grupo = [m for m in self.lista if m.tipo() == nombre]
            valores.append(sum(grupo) / len(grupo))
        fig, ax = plt.subplots()
        ax.bar(nombres, valores, color=colores)
        ax.set(title="Resistividad promedio por tipo de suelo", ylabel="ohm·m")
        ax.tick_params(axis="x", labelsize=8)
        return fig
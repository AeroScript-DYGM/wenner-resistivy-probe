import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

class Portada:
    def mostrar(self):
        fig, ax = plt.subplots(figsize=(8, 4.5))
        fig.patch.set_facecolor("#7a0c26")
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        ax.axis("off")
        textos = [(9, "INSTITUTO POLITECNICO NACIONAL", 16, "white"),
                  (7.8, "ESIME Zacatenco", 13, "#f4a259"),
                  (5.5, "Registro de resistividad\nen pozo a escala", 20, "white"),
                  (3, "Integrantes: Gonzalez Mellado Darick Yael | Gomez Garcia Jair Alejandro", 11, "#1e9101"),
                  (1.8, "Profesor(a): Maria Ivonne Villalba Guiterrez   Grupo: 1CM11", 11, "#1e9101"),
                  (0.6, "Diciembre 2026", 10, "white")]
        for y, texto, tam, color in textos:
            ax.text(5, y, texto, ha="center", va="center", fontsize=tam, color=color)
        return fig

    def logo(self):
        fig, ax = plt.subplots(figsize=(3, 3))
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        ax.axis("off")
        for y, color in [(1, "#5c4a3d"), (3, "#a9825a"), (5, "#e0c48f")]:
            ax.add_patch(Rectangle((1, y), 8, 2, color=color))
        for x, letra in zip([2, 4, 6, 8], "AMNB"):
            ax.plot([x, x], [6, 8.5], color="#0b2545", linewidth=4)
            ax.text(x, 9.2, letra, ha="center", fontsize=14, color="#e76f00")
        ax.text(5, 0.2, "GeoLog ESIME", ha="center", fontsize=12)
        return fig

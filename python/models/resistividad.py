from models.medicion import Medicion

PI = 3.14159265


class Resistividad(Medicion):            # herencia
    def __init__(self, profundidad, voltaje, corriente, a=0.05):
        super().__init__(profundidad, voltaje, corriente)
        self.a = a                       # separacion de electrodos en m

    def calcular(self):                  # Wenner: rho = 2*pi*a*V/I
        if self.corriente <= 0:
            return 0
        return 2 * PI * self.a * self.voltaje / self.corriente

    def describir(self):                 # polimorfismo
        return f"{super().describir()} | rho={self.calcular():.1f} ohm·m"

    def __add__(self, otra):             # sobrecarga +  (suma resistividades)
        valor = otra.calcular() if isinstance(otra, Resistividad) else otra
        return self.calcular() + valor

    __radd__ = __add__                   # permite usar sum()

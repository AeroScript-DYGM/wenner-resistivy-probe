from models.medicion import Medicion

PI = 3.14159265


class Resistividad(Medicion):            # herencia
    def __init__(self, muestra, delta_v, corriente_ma, a=0.20):
        super().__init__(muestra, delta_v, corriente_ma)
        self.a = a                       # separacion entre electrodos en m

    def calcular(self):                  # Wenner: rho = 2*pi*a*(dV/I)
        if self.corriente_ma <= 0:
            return 0
        resistencia = self.delta_v / (self.corriente_ma / 1000)
        return 2 * PI * self.a * resistencia

    def describir(self):                 # polimorfismo
        return f"{super().describir()} | rho={self.calcular():.1f} ohm·m"

    def __add__(self, otra):             # sobrecarga +  (suma resistividades)
        valor = otra.calcular() if isinstance(otra, Resistividad) else otra
        return self.calcular() + valor

    __radd__ = __add__                   # permite usar sum()
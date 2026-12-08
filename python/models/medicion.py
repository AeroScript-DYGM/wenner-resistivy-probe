class Medicion:
    """Clase base: una lectura del arreglo de electrodos."""

    def __init__(self, profundidad, voltaje, corriente):   # constructor
        self.profundidad = profundidad   # cm
        self.voltaje = voltaje           # V entre M y N
        self.corriente = corriente       # A entre A y B

    def __del__(self):                   # destructor
        pass

    def describir(self):
        return f"{self.profundidad} cm | V={self.voltaje:.3f} V | I={self.corriente * 1000:.2f} mA"

    def __lt__(self, otra):              # sobrecarga <  (permite ordenar)
        return self.profundidad < otra.profundidad

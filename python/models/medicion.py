class Medicion:
    """Clase base: una lectura que llega del ESP32."""

    def __init__(self, muestra, delta_v, corriente_ma):   # constructor
        self.muestra = muestra            # numero de muestra
        self.delta_v = delta_v            # V entre M y N
        self.corriente_ma = corriente_ma  # mA medidos en el shunt

    def __del__(self):                    # destructor
        pass

    def es_valida(self):
        # mismo criterio del firmware: corriente minima de 0.05 mA
        return self.delta_v > 0 and self.corriente_ma >= 0.05

    def describir(self):
        return f"#{self.muestra} | dV={self.delta_v:.4f} V | I={self.corriente_ma:.3f} mA"

    def __lt__(self, otra):               # sobrecarga <  (permite ordenar)
        return self.muestra < otra.muestra
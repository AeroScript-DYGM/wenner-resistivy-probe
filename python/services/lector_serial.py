from models.capa import Capa


class LectorSerial:
    """Interpreta las tramas del ESP32: texto, simulación o puerto serial.

    Formatos aceptados:
      DATA,muestra,delta_v,corriente_ma,rho,diagnostico   (puerto serial)
      muestra,espaciamiento_m,delta_v,corriente_ma,rho,diagnostico   (lecturas.csv)
      hora,muestra,delta_v,corriente_ma,rho,diagnostico   (archivo del PC)
    """

    def __init__(self, puerto="COM3", baudrate=115200, timeout=1.0):
        self.puerto = puerto
        self.baudrate = baudrate
        self.timeout = timeout

    def convertir_linea(self, linea):
        linea = linea.strip()
        if linea.startswith("DATA,"):
            linea = linea[5:]
        partes = [p.strip() for p in linea.split(",")]
        a = 0.20
        if len(partes) == 5:
            muestra, dv, i_ma = partes[0], partes[1], partes[2]
        elif len(partes) == 6 and ":" in partes[0]:
            muestra, dv, i_ma = partes[1], partes[2], partes[3]
        elif len(partes) == 6:
            muestra, dv, i_ma = partes[0], partes[2], partes[3]
            try:
                a = float(partes[1])
            except ValueError:
                return None
        else:
            return None                  # ERROR,circuito_abierto, encabezados...
        try:
            return Capa(int(float(muestra)), float(dv), float(i_ma), a)
        except ValueError:
            return None

    def leer_texto(self, texto):
        """Convierte las tramas del ESP32 en objetos Capa."""
        lista = []
        for linea in texto.strip().splitlines():
            capa = self.convertir_linea(linea)
            if capa is not None:
                lista.append(capa)
        return lista

    def simular(self):
        """20 lecturas de prueba (la muestra 10 es mala a propósito)."""
        lista = []
        n = 1
        while n <= 20:
            dv = 0.067 + (n % 5 - 2) * 0.002
            if n == 10:
                dv = 0.150
            lista.append(Capa(n, dv, 0.474))
            n += 1
        return lista

    def leer_serial(self, cantidad=20, puerto=None, espera=30):
        """Espera 'cantidad' lecturas del ESP32 (se manda una por cada pulsacion del boton).

        Se detiene si pasan 'espera' lecturas vacias seguidas (~1 s cada una).
        """
        import serial                    # pip install pyserial (solo si se usa)
        puerto_uso = puerto or self.puerto
        lista = []
        vacias = 0
        with serial.Serial(puerto_uso, self.baudrate, timeout=self.timeout) as esp32:
            while len(lista) < cantidad and vacias < espera:
                linea = esp32.readline().decode("utf-8", errors="ignore").strip()
                if linea == "":
                    vacias += 1
                    continue
                vacias = 0
                capa = self.convertir_linea(linea)
                if capa is not None:
                    lista.append(capa)
        return lista

    def escuchar(self, puerto=None):
        """Lectura continua en vivo desde el ESP32; entrega cada Capa conforme llega."""
        import serial                    # pip install pyserial (solo si se usa)
        puerto_uso = puerto or self.puerto
        with serial.Serial(puerto_uso, self.baudrate, timeout=self.timeout) as esp32:
            while True:
                linea = esp32.readline().decode("utf-8", errors="ignore").strip()
                if not linea:
                    continue
                if linea.startswith("ERROR"):
                    print(f"[SERIAL] {linea}")
                    continue
                for capa in self.leer_texto(linea):
                    yield capa


if __name__ == "__main__":
    lector = LectorSerial(puerto="COM3", baudrate=115200)
    try:
        for capa in lector.escuchar():
            print(capa.describir())
    except KeyboardInterrupt:
        print("\nLectura detenida.")
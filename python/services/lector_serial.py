import serial
from models.capa import Capa

R_SHUNT = 10.0  # ohms


class LectorSerial:
    """Lee líneas desde texto, simulación o puerto serial del ESP32 sin guardar ni calcular."""

    def __init__(self, puerto="COM3", baudrate=115200, timeout=1.0, r_shunt=R_SHUNT):
        self.puerto = puerto
        self.baudrate = baudrate
        self.timeout = timeout
        self.r_shunt = r_shunt

    def leer_texto(self, texto):
        """Convierte líneas 'profundidad,voltaje_MN,voltaje_shunt' en objetos Capa."""
        lista = []
        for linea in texto.strip().splitlines():
            linea = linea.strip()
            if not linea:
                continue
            if linea.startswith("DATA,"):
                linea = linea.removeprefix("DATA,")

            partes = [p.strip() for p in linea.split(",")]
            if len(partes) != 3:
                continue

            try:
                prof, v_mn, v_shunt = float(partes[0]), float(partes[1]), float(partes[2])
            except ValueError:
                continue

            if v_mn > 0 and v_shunt > 0:
                corriente = v_shunt / self.r_shunt
                lista.append(Capa(prof, v_mn, corriente))
        return lista

    def simular(self):
        """Genera una lista de prueba de objetos Capa para estratigrafía."""
        lista = []
        prof = 2
        while prof <= 30:
            if prof <= 10:
                rho = 900
            elif prof <= 20:
                rho = 180
            else:
                rho = 25
            rho = rho * (1 + (prof % 3 - 1) * 0.08)
            corriente = 0.002
            voltaje = rho * corriente / (2 * 3.14159265 * 0.05)
            lista.append(Capa(prof, voltaje, corriente))
            prof += 2
        return lista

    def leer_serial(self, cantidad=20, puerto=None):
        """Lee un número fijo de líneas del serial y devuelve los objetos Capa."""
        puerto_uso = puerto or self.puerto
        lineas = []
        with serial.Serial(puerto_uso, self.baudrate, timeout=self.timeout) as esp32:
            for _ in range(cantidad):
                linea = esp32.readline().decode("utf-8", errors="ignore").strip()
                if linea:
                    lineas.append(linea)
        return self.leer_texto("\n".join(lineas))

    def escuchar(self, puerto=None):
        """Lectura continua en vivo desde el ESP32; entrega cada Capa conforme llega."""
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
            print(capa)
    except KeyboardInterrupt:
        print("\nLectura detenida.")
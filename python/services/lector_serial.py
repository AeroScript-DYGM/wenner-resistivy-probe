from models.capa import Capa
 
R_SHUNT = 10   # ohms
 
 
class LectorSerial:
    """Interpreta lineas 'profundidad,voltaje_MN,voltaje_shunt' del monitor serial."""
 
    def leer_texto(self, texto):
        lista = []
        for linea in texto.strip().split("\n"):
            partes = linea.split(",")
            if len(partes) != 3:
                continue
            try:
                prof, v_mn, v_shunt = float(partes[0]), float(partes[1]), float(partes[2])
            except ValueError:
                continue
            if v_mn > 0 and v_shunt > 0:
                lista.append(Capa(prof, v_mn, v_shunt / R_SHUNT))   # I = V/R
        return lista
 
    def simular(self):
        lista = []
        prof = 2
        while prof <= 30:
            if prof <= 10:
                rho = 900
            elif prof <= 20:
                rho = 180
            else:
                rho = 25
            rho = rho * (1 + (prof % 3 - 1) * 0.08)     # pequena variacion
            corriente = 0.002
            voltaje = rho * corriente / (2 * 3.14159265 * 0.05)
            lista.append(Capa(prof, voltaje, corriente))
            prof += 2
        return lista
 
    def leer_serial(self, puerto="COM3", cantidad=20):   # para despues
        import serial                      # requiere: pip install pyserial
        lineas = []
        with serial.Serial(puerto, 115200, timeout=2) as esp32:
            for _ in range(cantidad):
                lineas.append(esp32.readline().decode("utf-8", errors="ignore").strip())
        return self.leer_texto("\n".join(lineas))
 
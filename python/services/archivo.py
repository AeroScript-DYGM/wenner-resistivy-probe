from services.lector_serial import LectorSerial

TOLERANCIA = 0.15   # se aceptan lecturas a +-15 % de la mediana

# AQUI VA LA DIRECCION DE LA CARPETA donde se guardan los txt (la carpeta debe existir).
# Usa "/" en vez de "\\". Ejemplo: "C:/Users/Yael/Documents/PozoEscala"
# Si se deja "" se guarda en la carpeta donde se ejecuta la app.
CARPETA = "python\datos"


class Archivo:
    def __init__(self, base="mediciones", carpeta=CARPETA):
        self.base = base                 # mediciones_1.txt, mediciones_2.txt...
        self.carpeta = carpeta

    def ruta(self, nombre):              # carpeta + nombre del archivo
        if self.carpeta == "":
            return nombre
        return self.carpeta + "/" + nombre

    def existe(self, nombre):
        try:
            with open(self.ruta(nombre), "r", encoding="utf-8"):
                return True
        except FileNotFoundError:
            return False

    def nombre_nuevo(self):              # primer nombre libre
        n = 1
        while self.existe(f"{self.base}_{n}.txt"):
            n += 1
        return f"{self.base}_{n}.txt"

    def ultimo(self):                    # ultimo txt guardado ("" si no hay)
        n = 1
        ultimo = ""
        while self.existe(f"{self.base}_{n}.txt"):
            ultimo = f"{self.base}_{n}.txt"
            n += 1
        return ultimo

    def optimas(self, lista):
        """Descarta lecturas invalidas y las que se alejan de la mediana."""
        validas = []
        for m in lista:
            if m.es_valida():
                validas.append(m)
        if len(validas) == 0:
            return []
        valores = []
        for m in validas:
            valores.append(m.calcular())
        valores.sort()
        mitad = len(valores) // 2
        if len(valores) % 2 == 1:
            mediana = valores[mitad]
        else:
            mediana = (valores[mitad - 1] + valores[mitad]) / 2
        buenas = []
        for m in validas:
            if abs(m.calcular() - mediana) <= mediana * TOLERANCIA:
                buenas.append(m)
        return buenas

    def guardar(self, lista):
        """Crea un txt nuevo con solo las lecturas optimas. Devuelve (nombre, cantidad)."""
        buenas = self.optimas(lista)
        if len(buenas) == 0:
            return "", 0
        nombre = self.nombre_nuevo()
        with open(self.ruta(nombre), "w", encoding="utf-8") as f:
            f.write("muestra,espaciamiento_m,delta_v,corriente_ma,resistividad_ohm_m,diagnostico\n")
            for m in buenas:
                f.write(f"{m.muestra},{m.a},{m.delta_v},{m.corriente_ma},{m.calcular():.2f},{m.tipo()}\n")
        return nombre, len(buenas)

    def contenido(self, nombre):         # texto del txt (para mostrarlo y descargarlo)
        with open(self.ruta(nombre), "r", encoding="utf-8") as f:
            return f.read()

    def cargar(self):
        """Carga el ultimo txt guardado. Devuelve (nombre, lista)."""
        nombre = self.ultimo()
        if nombre == "":
            return "", []
        with open(self.ruta(nombre), "r", encoding="utf-8") as f:
            return nombre, LectorSerial().leer_texto(f.read())
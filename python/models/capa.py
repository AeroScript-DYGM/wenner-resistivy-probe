from models.resistividad import Resistividad


class Capa(Resistividad):                # herencia en dos niveles
    def tipo(self):                      # mismos rangos que el firmware
        rho = self.calcular()
        if rho < 50:
            return "Suelo muy humedo / posible acuifero"
        elif rho < 200:
            return "Arcilla o limo humedo"
        elif rho < 1000:
            return "Arena o tierra moderadamente seca"
        else:
            return "Terreno muy seco o rocoso"

    def color(self):
        match self.tipo():
            case "Suelo muy humedo / posible acuifero":
                return "#3a7ca5"
            case "Arcilla o limo humedo":
                return "#5c4a3d"
            case "Arena o tierra moderadamente seca":
                return "#e0c48f"
            case _:
                return "#9e9e9e"

    def describir(self):                 # polimorfismo
        return f"{super().describir()} | {self.tipo()}"
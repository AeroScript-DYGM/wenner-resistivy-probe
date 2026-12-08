from models.resistividad import Resistividad


class Capa(Resistividad):                # herencia en dos niveles
    def tipo(self):                      # calibrar
        rho = self.calcular()
        if rho > 500:
            return "Seco"
        elif rho > 50:
            return "Humedo"
        return "Mojado"

    def color(self):
        match self.tipo():
            case "Seco":
                return "#e0c48f"
            case "Humedo":
                return "#a9825a"
            case _:
                return "#5c4a3d"

    def describir(self):                 # polimorfismo
        return f"{super().describir()} | {self.tipo()}"

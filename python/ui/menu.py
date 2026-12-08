import matplotlib.pyplot as plt
import streamlit as st

from services.archivo import Archivo
from services.graficas import Graficas
from services.lector_serial import LectorSerial
from ui.portada import Portada


class Menu:
    def __init__(self):
        self.lector = LectorSerial()
        self.archivo = Archivo()
        if "datos" not in st.session_state:
            st.session_state.datos = []

    def mostrar(self):                   # Streamlit repite el script en cada clic
        opcion = st.sidebar.radio("Menú", ["Inicio", "Capturar", "Resultados",
                                           "Gráficas", "Archivo", "Salir"])
        match opcion:
            case "Inicio":
                self.inicio()
            case "Capturar":
                self.capturar()
            case "Resultados":
                self.resultados()
            case "Gráficas":
                self.graficas()
            case "Archivo":
                self.archivos()
            case "Salir":
                self.salir()

    def inicio(self):
        self.dibujar(Portada().logo(), ancho=False)
        st.write("Bienvenido. Captura o simula mediciones para comenzar.")

    def dibujar(self, fig, ancho=True):
        destino = st if ancho else st.columns(3)[1]   # logo centrado y chico
        destino.pyplot(fig)
        plt.close(fig)
# Quitar
    def capturar(self):
        subido = st.file_uploader("Archivo TXT de lecturas", type="txt")
        if subido is not None and st.button("Cargar TXT"):
            texto_txt = subido.getvalue().decode("utf-8", errors="ignore")
            st.session_state.datos = self.lector.leer_texto(texto_txt)
            st.success(f"{len(st.session_state.datos)} lecturas cargadas")
        texto = st.text_area("profundidad_cm, voltaje_MN, voltaje_shunt", "5,1.80,0.020")
        if st.button("Agregar lecturas"):
            nuevas = self.lector.leer_texto(texto)
            st.session_state.datos.extend(nuevas)
            st.success(f"{len(nuevas)} lecturas agregadas")
        if st.button("Usar datos simulados"):
            st.session_state.datos = self.lector.simular()
            st.success("Simulación cargada (no son mediciones reales)")

    def resultados(self):
        datos = st.session_state.datos
        if not datos:
            st.warning("Aún no hay datos")
            return
        datos.sort()
        for m in datos:
            st.write(m.describir())
        st.metric("Resistividad promedio (ohm·m)", f"{sum(datos) / len(datos):.1f}")
        if st.button("Borrar última"):
            datos.pop()
            st.rerun()

    def graficas(self):
        if not st.session_state.datos:
            st.warning("Aún no hay datos")
            return
        g = Graficas(st.session_state.datos)
        for fig in [g.registro(), g.voltaje_corriente(), g.promedios()]:
            self.dibujar(fig)

    def archivos(self):
        if st.button("Guardar"):
            self.archivo.guardar(st.session_state.datos)
            st.success("Datos guardados en mediciones.txt")
        if st.button("Cargar"):
            st.session_state.datos = self.archivo.cargar()
            st.success(f"{len(st.session_state.datos)} lecturas cargadas")

    def salir(self):
        if st.button("Cerrar sesión"):
            st.session_state.acceso = False
            st.rerun()
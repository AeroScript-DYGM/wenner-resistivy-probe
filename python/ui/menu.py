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
    def leer_esp32(self, puerto, cantidad):
        st.info("Presiona el botón del ESP32 para cada medición...")
        try:
            nuevas = self.lector.leer_serial(cantidad, puerto)
        except ImportError:
            st.error("Falta pyserial: pip install pyserial")
            return
        except Exception as error:
            st.error(f"No se pudo leer {puerto}: {error}")
            return
        st.session_state.datos = nuevas
        st.success(f"Se leyeron {len(nuevas)} lecturas (todas, sin filtrar)")
 
    def capturar(self):
        st.subheader("Leer directo del ESP32")
        puerto = st.text_input("Puerto", "COM3")
        cantidad = st.number_input("Lecturas a recibir", min_value=1, max_value=200, value=10)
        if st.button("Leer del ESP32"):
            self.leer_esp32(puerto, int(cantidad))
        st.subheader("Cargar lecturas ya hechas")
        subido = st.file_uploader("Archivo de lecturas (TXT o CSV)", type=["txt", "csv"])
        if subido is not None and st.button("Cargar archivo"):
            texto_arch = subido.getvalue().decode("utf-8", errors="ignore")
            st.session_state.datos = self.lector.leer_texto(texto_arch)
            st.success(f"{len(st.session_state.datos)} lecturas cargadas")
        texto = st.text_area("Tramas del ESP32", "DATA,1,0.0662,0.473,175.9,Arcilla o limo humedo")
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
        col1, col2 = st.columns(2)
        col1.metric("Lecturas", len(datos))
        col2.metric("ρ promedio (ohm·m)", f"{sum(datos) / len(datos):.1f}")
        for m in datos:
            st.write(m.describir())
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
            total = len(st.session_state.datos)
            nombre, n = self.archivo.guardar(st.session_state.datos)
            if n == 0:
                st.warning("No hay lecturas óptimas para guardar")
            else:
                st.success(f"Se creó {nombre} con {n} lecturas óptimas de {total} (descartadas: {total - n})")
        if st.button("Cargar"):
            nombre, lista = self.archivo.cargar()
            if nombre == "":
                st.warning("Aún no hay archivos guardados")
            else:
                st.session_state.datos = lista
                st.success(f"{len(lista)} lecturas cargadas de {nombre}")
 
    def salir(self):
        if st.button("Cerrar sesión"):
            st.session_state.acceso = False
            st.rerun()
 
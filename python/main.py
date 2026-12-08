import matplotlib.pyplot as plt
import streamlit as st

from ui.menu import Menu
from ui.password import Password
from ui.portada import Portada

st.set_page_config(page_title="Pozo a escala")

if not st.session_state.get("acceso", False):
    figura = Portada().mostrar()
    st.pyplot(figura)
    plt.close(figura)
    Password().pantalla()
else:
    st.title("Registro de resistividad")
    Menu().mostrar()

import streamlit as st


class Password:
    def __init__(self, usuario="equipo", clave="pozo2026"):
        self.__usuario = usuario          # atributos privados
        self.__clave = clave

    def validar(self, usuario, clave):
        return usuario.strip().lower() == self.__usuario and clave == self.__clave

    def pantalla(self):
        usuario = st.text_input("Usuario")
        clave = st.text_input("Contrasenia", type="password")   # se oculta
        if st.button("Ingresar"):
            if self.validar(usuario, clave):
                st.session_state.acceso = True
                st.rerun()
            else:
                st.error("Usuario o contrasenia incorrectos")

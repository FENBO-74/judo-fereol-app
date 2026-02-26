import streamlit as st
import pandas as pd
import os
import subprocess
import time

st.set_page_config(page_title="Application Judo Féréol", layout="wide")

# Identifiants
USERNAME = "fereol"
PASSWORD = "judo2024"

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

def login():
    if st.session_state.username == USERNAME and st.session_state.password == PASSWORD:
        st.session_state.authenticated = True
    else:
        st.error("Nom d'utilisateur ou mot de passe incorrect")

# ==========================
# PAGE LOGIN
# ==========================
if not st.session_state.authenticated:

    # Centrage horizontal
    col1, col2, col3 = st.columns([1,2,1])

    with col2:

        # Titre plus grand et centré
        st.markdown(
            "<h1 style='text-align: center; font-size: 48px;'>🔐 Authentification</h1>",
            unsafe_allow_html=True
        )

        st.markdown("<br>", unsafe_allow_html=True)

        # Champs alignés et plus larges
        st.text_input("Nom d'utilisateur", key="username")
        st.text_input("Mot de passe", type="password", key="password")

        st.markdown("<br>", unsafe_allow_html=True)

        # Bouton large
        st.button("Se connecter", use_container_width=True, on_click=login)

# ==========================
# PAGE PRINCIPALE
# ==========================
else:

    st.sidebar.success("Connecté avec succès ✅")
    menu = st.sidebar.radio("Navigation", ["Accueil", "Album Judo de Féréol"])

    if menu == "Accueil":
        st.title("🏠 Accueil")
        st.write("Bienvenue sur l'application Judo de Féréol.")

    elif menu == "Album Judo de Féréol":
        st.title("🥋 Album Judo de Féréol")
        st.write("Voici l'album photo de Féréol.")

        st.image("https://via.placeholder.com/400x300.png?text=Photo+1", caption="Compétition")
        st.image("https://via.placeholder.com/400x300.png?text=Photo+2", caption="Entraînement")
        st.image("https://via.placeholder.com/400x300.png?text=Photo+3", caption="Médaille")

        if st.button("Se déconnecter"):
            st.session_state.authenticated = False
            st.rerun()
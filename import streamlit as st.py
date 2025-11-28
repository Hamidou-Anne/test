import streamlit as st

# Titre de l'application
st.title("Ma première application Streamlit")

# Texte simple
st.write("Bienvenue dans cette petite démo Streamlit !")

# Champ de saisie
nom = st.text_input("Entrez votre nom :")

# Bouton
if st.button("Valider"):
    st.success(f"Bonjour {nom} 👋 ! Ravi de vous voir ici.")

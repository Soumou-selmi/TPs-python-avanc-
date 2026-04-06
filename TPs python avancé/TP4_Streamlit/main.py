import streamlit as st
import requests

st.title("🌐 Gestionnaire de Posts")

page = st.sidebar.selectbox("Navigation", ["Voir un Post", "Créer un Post"])

if page == "Voir un Post":
    st.header("📖 Voir un Post")
    post_id = st.number_input("ID du post", min_value=1, max_value=100, value=1)
    if st.button("Afficher"):
        r = requests.get(f"https://jsonplaceholder.typicode.com/posts/{post_id}")
        if r.status_code == 200:
            data = r.json()
            st.success("✅ Post trouvé!")
            st.write("**Titre:**", data["title"])
            st.write("**Contenu:**", data["body"])
        else:
            st.error("❌ Post non trouvé")

elif page == "Créer un Post":
    st.header("✏️ Créer un Post")
    title = st.text_input("Titre")
    body = st.text_area("Contenu")
    if st.button("Envoyer"):
        if title and body:
            data = {"title": title, "body": body, "userId": 1}
            r = requests.post("https://jsonplaceholder.typicode.com/posts", json=data)
            if r.status_code == 201:
                st.success("✅ Post créé!")
                st.json(r.json())
        else:
            st.warning("⚠️ Remplir tous les champs!")
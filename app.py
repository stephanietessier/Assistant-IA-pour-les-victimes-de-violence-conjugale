
import streamlit as st
from src.safety_assistant import (
    load_resources,
    assess_urgency,
    recommend_resources,
    safety_plan_checklist,
    privacy_notice,
)

st.set_page_config(
    page_title="Assistant IA — Violence conjugale",
    page_icon="🕊️",
    layout="wide"
)

st.markdown("""
<style>
.quick-exit {
    background-color:#222;
    color:white;
    padding:0.7rem 1rem;
    border-radius:0.5rem;
    text-decoration:none;
    font-weight:700;
}
.warning-box {
    background:#fff3cd;
    border:1px solid #ffeeba;
    padding:1rem;
    border-radius:0.7rem;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<a class="quick-exit" href="https://www.google.com">Sortie rapide</a>', unsafe_allow_html=True)

st.title("🕊️ Assistant IA pour victimes de violence conjugale")
st.caption("Prototype d'orientation, de sécurité et de ressources — données fictives et modifiables.")

st.error(
    "Si vous êtes en danger immédiat, contactez les services d'urgence de votre pays ou cherchez un lieu sûr. "
    "Cette application ne remplace pas une aide humaine spécialisée."
)

st.info(privacy_notice())

resources = load_resources()

tab1, tab2, tab3, tab4 = st.tabs([
    "💬 Orientation",
    "📍 Ressources",
    "🧭 Plan de sécurité",
    "⚖️ Éthique"
])

with tab1:
    st.subheader("Décrire la situation sans information personnelle")
    st.write("Évitez d'écrire votre nom, adresse, téléphone ou détails permettant de vous identifier.")
    message = st.text_area(
        "Message :",
        "J'ai peur de rentrer à la maison ce soir et j'aimerais trouver une ressource sécuritaire."
    )

    if st.button("Analyser prudemment"):
        risk = assess_urgency(message)
        st.write("**Niveau estimé :**", risk["niveau"])
        st.write(risk["conseil"])

        if risk["mots_detectes"]:
            st.write("**Signaux détectés :**", ", ".join(risk["mots_detectes"]))

        st.subheader("Ressources suggérées")
        recs = recommend_resources(message, resources, top_n=3)
        st.dataframe(recs, use_container_width=True)

with tab2:
    st.subheader("Répertoire de ressources fictives")
    city = st.selectbox("Filtrer par ville", ["Toutes"] + sorted(resources["ville"].unique().tolist()))
    rtype = st.selectbox("Filtrer par type", ["Tous"] + sorted(resources["type"].unique().tolist()))

    filtered = resources.copy()
    if city != "Toutes":
        filtered = filtered[filtered["ville"] == city]
    if rtype != "Tous":
        filtered = filtered[filtered["type"] == rtype]

    st.dataframe(filtered, use_container_width=True)

with tab3:
    st.subheader("Checklist générale de plan de sécurité")
    st.warning("À personnaliser avec une ressource spécialisée. Ne prenez pas de risque pour préparer un départ.")
    for item in safety_plan_checklist():
        st.checkbox(item)

with tab4:
    st.subheader("Principes éthiques du projet")
    st.markdown("""
- Ne pas diagnostiquer.
- Ne pas culpabiliser.
- Ne pas collecter d'informations personnelles.
- Ne pas enregistrer les conversations sensibles.
- Prévoir une sortie rapide.
- Prévoir un mode discret.
- Afficher les limites de l'IA.
- Privilégier les ressources humaines spécialisées.
- Adapter les ressources au territoire réel avant déploiement.
""")

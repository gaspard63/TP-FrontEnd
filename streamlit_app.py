import requests
import streamlit as st

st.set_page_config(page_title="Housing Price Predictor", page_icon="🏠")

st.title("🏠 Prédiction de prix immobilier")
st.caption("Frontend Streamlit — interroge une API FastAPI déployée sur GitHub Codespaces")

# URL du backend, configurable dans la barre laterale
default_url = "https://votre-codespace-8000.app.github.dev"
backend_url = st.sidebar.text_input(
    "URL du backend (Codespaces)", value=default_url,
    help="Colle ici l'URL publique de ton API Codespaces, sans slash final"
).rstrip("/")

st.sidebar.markdown("---")
st.sidebar.write("Vérifie que l'API répond :")
if st.sidebar.button("Tester /health"):
    try:
        r = requests.get(f"{backend_url}/health", timeout=10)
        st.sidebar.success(r.json())
    except Exception as e:
        st.sidebar.error(f"Erreur : {e}")

tab_single, tab_batch = st.tabs(["Prédiction unique", "Prédiction par lot"])

with tab_single:
    st.subheader("Caractéristiques du logement")
    col1, col2 = st.columns(2)
    with col1:
        med_inc = st.number_input("Revenu médian (MedInc)", value=8.3, step=0.1)
        house_age = st.number_input("Âge moyen des logements (HouseAge)", value=41.0, step=1.0)
        ave_rooms = st.number_input("Nombre moyen de pièces (AveRooms)", value=6.9, step=0.1)
        ave_bedrms = st.number_input("Nombre moyen de chambres (AveBedrms)", value=1.0, step=0.1)
    with col2:
        population = st.number_input("Population du quartier", value=322.0, step=1.0)
        ave_occup = st.number_input("Occupation moyenne (AveOccup)", value=2.5, step=0.1)
        latitude = st.number_input("Latitude", value=37.88, step=0.01, format="%.2f")
        longitude = st.number_input("Longitude", value=-122.23, step=0.01, format="%.2f")

    if st.button("Prédire le prix", type="primary"):
        payload = {
            "MedInc": med_inc,
            "HouseAge": house_age,
            "AveRooms": ave_rooms,
            "AveBedrms": ave_bedrms,
            "Population": population,
            "AveOccup": ave_occup,
            "Latitude": latitude,
            "Longitude": longitude,
        }
        try:
            r = requests.post(f"{backend_url}/predict", json=payload, timeout=15)
            r.raise_for_status()
            result = r.json()
            value = result["predicted_house_value"]
            st.success(f"💰 Valeur médiane prédite : **{value} (x100 000 $)**, soit environ **{value * 100_000:,.0f} $**")
        except Exception as e:
            st.error(f"Erreur lors de l'appel à l'API : {e}")

with tab_batch:
    st.subheader("Prédiction pour plusieurs logements (CSV)")
    st.caption("Colonnes attendues : MedInc, HouseAge, AveRooms, AveBedrms, Population, AveOccup, Latitude, Longitude")
    uploaded = st.file_uploader("Charger un fichier CSV", type=["csv"])
    if uploaded is not None:
        import pandas as pd
        df = pd.read_csv(uploaded)
        st.dataframe(df)
        if st.button("Prédire pour tous les logements"):
            try:
                payload = df.to_dict(orient="records")
                r = requests.post(f"{backend_url}/predict_batch", json=payload, timeout=30)
                r.raise_for_status()
                predictions = r.json()["predicted_house_values"]
                df["predicted_house_value"] = predictions
                st.success("Prédictions calculées :")
                st.dataframe(df)
            except Exception as e:
                st.error(f"Erreur lors de l'appel à l'API : {e}")

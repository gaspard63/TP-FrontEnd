# 🏠 Housing Price Predictor — Frontend Streamlit

Client léger Streamlit qui interroge l'API FastAPI de prédiction de prix
immobilier (dataset California Housing), déployée sur GitHub Codespaces.

Repo backend : https://github.com/gaspard63/housing-api

## Fonctionnement

1. Colle l'URL publique de ton backend Codespaces dans la barre latérale
   (ex: `https://gaspard63-housing-api-xxxxx-8000.app.github.dev`)
2. Onglet **Prédiction unique** : renseigne les caractéristiques d'un
   logement et clique sur "Prédire le prix"
3. Onglet **Prédiction par lot** : charge un CSV contenant plusieurs
   logements pour obtenir toutes les prédictions d'un coup (endpoint bonus
   `/predict_batch`)

## Lancer en local

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Déploiement

Déployé sur [Streamlit Community Cloud](https://streamlit.io) à partir de
ce dépôt, fichier principal `streamlit_app.py`.

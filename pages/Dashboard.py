import streamlit as st
import pandas as pd
import json
from collections import Counter

def load_data():
    """Loads validated responses from the JSON file."""
    try:
        with open("validated_responses.json", "r") as f:
            data = json.load(f)
            return [item['prompt'] for item in data]
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def main():
    st.set_page_config(
        page_title="Dashboard de Statistiques",
        page_icon="📊",
        layout="wide"
    )

    st.title("📊 Dashboard de Statistiques")
    st.caption("Analyse des demandes les plus fréquentes.")

    prompts = load_data()

    if not prompts:
        st.warning("Aucune donnée disponible pour le moment. Validez des réponses dans le chatbot pour voir les statistiques.")
        return

    # Compter la fréquence des prompts
    prompt_counts = Counter(prompts)
    df = pd.DataFrame(prompt_counts.items(), columns=['Prompt', 'Fréquence'])
    df = df.sort_values(by='Fréquence', ascending=False).reset_index(drop=True)

    st.header("Prompts les plus fréquents")

    # Afficher un graphique à barres
    st.bar_chart(df.set_index('Prompt')['Fréquence'])

    # Afficher les données brutes dans un tableau
    st.header("Détails des données")
    st.dataframe(df)

if __name__ == "__main__":
    main()

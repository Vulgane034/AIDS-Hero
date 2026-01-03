import streamlit as st
import google.genai as genai
from reasoning_engine import ReasoningEngine
import re
import sys

def main():
    try:
        # --- CONFIGURATION ---
        st.set_page_config(
            page_title="MediBot Expert",
            page_icon="💊",
            layout="centered"
        )

        # --- INITIALIZATION ---
        API_KEY = "AIzaSyDJ66yiEJlFNgTqMKqGmJZPNE6sQ5KAf2M"
        genai.configure(api_key=API_KEY)
        reasoning_engine = ReasoningEngine()
        st.success("Application initialized successfully.")

        # --- INTERFACE UTILISATEUR ---
        st.title("💊 MediBot : Assistant Expert")
        st.caption("Un système qui raisonne sur vos symptômes.")

        with st.sidebar:
            st.info("Ce chatbot est un démonstrateur de raisonnement médical simplifié.")
            if st.button("Nouvelle Conversation"):
                st.session_state.messages = []
                st.rerun()

        # --- HISTORIQUE DE CHAT ---
        if "messages" not in st.session_state:
            st.session_state.messages = []

        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        # --- TRAITEMENT DE L'ENTRÉE UTILISATEUR ---
        if prompt := st.chat_input("Décrivez vos symptômes..."):
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)

            with st.chat_message("assistant"):
                # 1. Analyse et Raisonnement
                analysis = reasoning_engine.analyze_prompt(prompt)
                reasoning = reasoning_engine.reason(analysis)

                # 2. Construction du Prompt Structuré pour le LLM
                structured_prompt = f"""
                **Raisonnement Interne (Ne pas afficher à l'utilisateur) :**
                - Symptômes identifiés : {reasoning['Symptômes identifiés']}
                - Contexte détecté : {reasoning['Contexte']}
                - Hypothèses possibles : {reasoning['Hypothèses possibles']}
                - Degrés flous : {analysis['degres_flous']}

                **Instructions pour le LLM :**
                Tu es un assistant médical qui doit formuler une réponse prudente et explicable.
                En te basant UNIQUEMENT sur le raisonnement ci-dessus, rédige une réponse qui respecte TOUTES les règles suivantes :
                1.  **Incertitude Obligatoire** : Ne donne JAMAIS de réponse affirmative.
                2.  **Format de Sortie** : La réponse DOIT commencer par un niveau de confiance (Faible, Moyen, Élevé) suivi d'une justification du doute.
                3.  **Explicabilité** : Inclure une section "Pourquoi le système dit cela ?" en langage simple.
                4.  **Sobriété** : Sois bref, ne liste pas plus de 2 symptômes ou hypothèses. Pose au maximum 1 ou 2 questions si c'est crucial. Ne donne aucun conseil médical définitif.
                5.  **Ton** : Adopte un ton rassurant mais prudent, en conseillant toujours de consulter un médecin.
                """

                # 3. Génération de la Réponse
                try:
                    model = genai.GenerativeModel('gemini-1.5-flash')
                    response = model.generate_content(structured_prompt)
                    llm_output = response.text

                    # 4. Formatage Final de la Réponse
                    confidence_match = re.search(r"Niveau de confiance : (\w+)", llm_output, re.IGNORECASE)
                    explanation_match = re.search(r"Pourquoi le système dit cela \?([\s\S]+)", llm_output, re.IGNORECASE)

                    confidence = confidence_match.group(1) if confidence_match else "Non spécifié"
                    explanation = explanation_match.group(1).strip() if explanation_match else "Explication non fournie."
                    main_content = re.sub(r"Niveau de confiance : \w+", "", llm_output, flags=re.IGNORECASE)
                    main_content = re.sub(r"Pourquoi le système dit cela \?[\s\S]+", "", main_content, flags=re.IGNORECASE).strip()

                    final_response = f"""
                    **Niveau de confiance : {confidence}**

                    *Justification du doute : {main_content}*

                    ---

                    **Pourquoi le système dit cela ?**

                    {explanation}
                    """

                    st.markdown(final_response)
                    st.session_state.messages.append({"role": "assistant", "content": final_response})

                except Exception as e:
                    st.error(f"Désolé, une erreur est survenue lors de la génération de la réponse : {e}")

    except Exception as e:
        st.error(f"An unexpected error occurred: {e}")
        st.stop()

if __name__ == "__main__":
    main()

import streamlit as st
import google.genai as genai
from config import API_KEY
import json
from recommendations import get_recommendations

def load_validated_responses():
    """Loads validated responses from the JSON file."""
    try:
        with open("validated_responses.json", "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_validated_response(prompt, response):
    """Saves a validated response to the JSON file."""
    responses = load_validated_responses()
    responses.append({"prompt": prompt, "response": response})
    with open("validated_responses.json", "w") as f:
        json.dump(responses, f, indent=4)

# CONFIG PAGE (DOIT ÊTRE EN PREMIER)
st.set_page_config(
    page_title="MediBot Expert",
    page_icon="💊",
    layout="centered"
)

# CONFIG API
genai.configure(api_key=API_KEY)

# STYLE (OPTIONNEL)
st.markdown("""
<style>
.chat-message {
    font-size: 16px;
}
</style>
""", unsafe_allow_html=True)

# SIDEBAR
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/387/387561.png", width=100)
    st.title("Configuration")
    st.info("Ce chatbot utilise Gemini 1.5 Flash.")
    st.warning("⚠️ Cette IA ne remplace pas un médecin.")
    if st.button("Effacer la conversation"):
        st.session_state.messages = []
        st.rerun()

# TITRE
st.title("💊 MediBot : Assistant Expert")
st.caption("Assistant médical à but informatif uniquement.")

# MODEL
model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    system_instruction="""
    Tu es un assistant médical expert.
    - Rappelle que tu es une IA
    - Pose des questions sur les symptômes
    - Ne prescris jamais de médicaments
    - Conseille toujours de consulter un médecin
    """
)

# HISTORIQUE
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# INPUT
if prompt := st.chat_input("Ex: J'ai mal à la gorge depuis hier"):
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        validated_responses = load_validated_responses()
        recommendation = get_recommendations(prompt, validated_responses)

        if recommendation:
            st.markdown("Réponse recommandée :")
            st.info(recommendation)
            if st.button("Utiliser cette réponse"):
                answer = recommendation
            else:
                try:
                    response = model.generate_content(prompt)
                    answer = response.text
                except Exception as e:
                    st.error(f"Erreur API : {e}")
                    answer = None
        else:
            try:
                response = model.generate_content(prompt)
                answer = response.text
            except Exception as e:
                st.error(f"Erreur API : {e}")
                answer = None

        if answer:
            st.markdown(answer)
            st.session_state.messages.append({"role": "assistant", "content": answer})
            if st.button("Valider cette réponse", key=f"validate_{len(st.session_state.messages)}"):
                save_validated_response(prompt, answer)
                st.success("Réponse validée !")

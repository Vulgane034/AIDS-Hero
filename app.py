import streamlit as st
import google.generativeai as genai

# CONFIG PAGE (DOIT ÊTRE EN PREMIER)
st.set_page_config(
    page_title="MediBot Expert",
    page_icon="💊",
    layout="centered"
)

# CONFIG API
API_KEY = "AIzaSyDJ66yiEJlFNgTqMKqGmJZPNE6sQ5KAf2M"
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
        try:
            response = model.generate_content(prompt)
            answer = response.text
            st.markdown(answer)
            st.session_state.messages.append({"role": "assistant", "content": answer})
        except Exception as e:
            st.error(f"Erreur API : {e}")

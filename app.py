import streamlit as st
import google.generativeai as genai

# Configure your API Key (Replace with a real key if you decide to run it)
genai.configure(api_key="YOUR_GEMINI_API_KEY")

model = genai.GenerativeModel('gemini-1.5-flash')

st.set_page_config(page_title="EduChat - SDG 4", page_icon="📚")
st.title("📚 EduChat: Personalized AI Tutor")
st.write("Ask me to explain any topic, and I will break it down like a patient tutor.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("What topic are you struggling with today?")

if prompt:
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("assistant"):
        tutor_prompt = f"Act as a patient, encouraging tutor. Explain the following concept simply and clearly: {prompt}"
        # We wrap this in a try-except block just in case the API key is missing
        try:
            response = model.generate_content(tutor_prompt)
            st.markdown(response.text)
            st.session_state.messages.append({"role": "assistant", "content": response.text})
        except Exception as e:
            error_msg = "Please add a valid Gemini API key to the code to use the AI."
            st.markdown(error_msg)
            st.session_state.messages.append({"role": "assistant", "content": error_msg})

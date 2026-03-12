import streamlit as st
from chatbot import chatbot_response
from speech_to_text import recognize_speech

st.title("🎙 Speech Enabled Chatbot")

st.write("You can interact with the chatbot using TEXT or VOICE.")


# TEXT INPUT
user_text = st.text_input("Type your message")


if st.button("Send Text"):

    if user_text != "":
        response = chatbot_response(user_text)

        st.write("User:", user_text)
        st.write("Bot:", response)


# VOICE INPUT
if st.button("Speak"):

    speech_text = recognize_speech()

    st.write("You said:", speech_text)

    response = chatbot_response(speech_text)

    st.write("Bot:", response)
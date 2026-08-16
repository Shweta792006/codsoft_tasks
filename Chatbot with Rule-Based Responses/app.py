import streamlit as st
from chatbot import get_response


# Page configuration
st.set_page_config(
    page_title="Rule-Based AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Title
st.title("🤖 Rule-Based AI Chatbot")
st.write("Ask me something and I'll try to help!")


# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Display previous conversation
for message in st.session_state.messages:

    if message["role"] == "user":
        st.markdown("**You:** " + message["content"])

    else:
        st.markdown("**Bot:** " + message["content"])


# User input
user_input = st.text_input(
    "Type your message:",
    key="user_input"
)


# Send button
if st.button("Send"):

    if user_input.strip():

        # Save user message
        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        # Generate response
        response = get_response(user_input)

        # Save bot response
        st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })

        # Rerun the app
        st.experimental_rerun()
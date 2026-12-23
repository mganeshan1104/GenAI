import os

import streamlit as st
from dotenv import load_dotenv
from google import genai

# --------------------------------------------------
# 1. Load environment variables
# --------------------------------------------------

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("Gemini API key not found. Add GEMINI_API_KEY to your .env file.")
    st.stop()

# --------------------------------------------------
# 2. Configure Gemini client
# --------------------------------------------------

client = genai.Client(api_key=api_key)

MODEL_NAME = "gemini-2.5-flash"

# --------------------------------------------------
# 3. Streamlit page configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Gemini AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# --------------------------------------------------
# 4. Application title
# --------------------------------------------------

st.title("🤖 Gemini AI Chatbot")

st.caption(
    "A conversational AI assistant built using "
    "Python, Google Gemini API, and Streamlit."
)

# --------------------------------------------------
# 5. Initialize chat history
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# --------------------------------------------------
# 6. Sidebar
# --------------------------------------------------

with st.sidebar:

    st.header("⚙️ Settings")

    st.write(f"**Model:** {MODEL_NAME}")

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.subheader("About")

    st.write(
        "This AI chatbot uses Google's Gemini model "
        "to generate real-time conversational responses."
    )

# --------------------------------------------------
# 7. Display previous messages
# --------------------------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --------------------------------------------------
# 8. Get user input
# --------------------------------------------------

user_prompt = st.chat_input("Ask me anything...")

if user_prompt:

    # Save user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_prompt
        }
    )

    # Display user message
    with st.chat_message("user"):
        st.markdown(user_prompt)

    # --------------------------------------------------
    # 9. Prepare conversation context
    # --------------------------------------------------

    conversation = []

    for message in st.session_state.messages:

        role_name = (
            "User"
            if message["role"] == "user"
            else "Assistant"
        )

        conversation.append(
            f"{role_name}: {message['content']}"
        )

    full_prompt = f"""
You are a helpful, professional, and friendly AI assistant.

Answer the user's questions clearly and accurately.

Conversation:
{chr(10).join(conversation)}

Assistant:
"""

    # --------------------------------------------------
    # 10. Generate Gemini response
    # --------------------------------------------------

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:

                response = client.models.generate_content(
                    model=MODEL_NAME,
                    contents=full_prompt
                )

                ai_response = response.text

                st.markdown(ai_response)

            except Exception as error:

                ai_response = (
                    "Sorry, I encountered an error while "
                    "generating the response."
                )

                st.error(ai_response)
                st.exception(error)

    # --------------------------------------------------
    # 11. Save AI response
    # --------------------------------------------------

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": ai_response
        }
    )


import streamlit as st
from backend import ChatBot

bot=ChatBot()
st.set_page_config(
    page_title="PyTutor AI",
    page_icon="🐍",
    layout="centered"
)

st.title("🐍 PyTutor AI")
st.subheader("Learn Python step by step")


if "first_load" not in st.session_state:
    st.session_state.first_load = True
    st.balloons()


if "message_history" not in st.session_state:
    st.session_state.message_history = []


with st.sidebar:
    st.title("🐍 PyTutor AI")
    st.write("Your personal Python learning assistant.")

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.message_history = []
        bot.reset()
        st.rerun()


if not st.session_state.message_history:
    st.info(
        "Hey! 👋 I'm PyTutor, your personal Python tutor. "
        "Ask me anything about Python, programming, or your coding journey!"
    )

    st.markdown("### Try asking me:")
    
    suggestions = [
        "What is Python?",
        "Explain Python loops",
        "What are Python functions?",
        "Give me a beginner Python exercise"
    ]

    for prompt in suggestions:
        if st.button(prompt, use_container_width=True):
            st.session_state.message_history.append(
                {"role": "user", "content": prompt}
            )
            with st.spinner("PyTutor is thinking... 🐍"):
                bot_answer = bot.chat(prompt)
            st.session_state.message_history.append(
                {"role": "assistant", "content": bot_answer}
            )
            st.rerun()

for message in st.session_state.message_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


user_input = st.chat_input("Ask me anything about Python...")


if user_input:
    st.session_state.message_history.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("PyTutor is thinking... 🐍"):
            bot_answer = bot.chat(user_input)

        st.markdown(bot_answer)

    st.session_state.message_history.append({
        "role": "assistant",
        "content": bot_answer
    })

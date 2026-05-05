import streamlit as st
from test_agent import ask_question

st.set_page_config(page_title="AI Risk Agent", layout="centered")

st.title("🤖 AI Risk Analysis Agent")
st.write("Ask questions based on your enterprise data")

# Chat history (optional)
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Input
query = st.text_input("Ask your question:")

if query:
    answer = ask_question(query)

    # Save history
    st.session_state.chat_history.append(("You", query))
    st.session_state.chat_history.append(("Bot", answer))

# Display chat
for role, msg in st.session_state.chat_history:
    if role == "You":
        st.markdown(f"**🧑 You:** {msg}")
    else:
        st.markdown(f"**🤖 Bot:** {msg}")
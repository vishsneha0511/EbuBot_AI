
import streamlit as st
import requests

st.set_page_config(
    page_title="EduBot",
    page_icon="🎓",
    layout="centered"
)

st.markdown("""
<style>
.main .block-container{
    max-width: 850px;
    padding-top: 2rem;
}

[data-testid="stChatMessage"]{
    width: 100%;
}

footer{
    visibility:hidden;
}
</style>
""",
unsafe_allow_html=True)


col1, col2 = st.columns([3, 2])

with col1:
    st.title("🎓 EduBot")
    st.caption("Your AI Study Assistant")

with col2:
    st.markdown(
        """
        <div style='text-align:right; padding-top:20px;'>
        <small>
        Built by <b>Sneha Vishwakarma</b> 👽<br>
        Powered by Mistral + RAG 🚀
        </small>
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown("""
### How can I assist you today?

""")

# Sidebar
with st.sidebar:
    st.header("📚 EduBot")
    st.write("Ask questions about:")
    st.write("• JEE")
    st.write("• NEET")
    st.write("• NIMCET")
    st.write("• UPSC")
    st.write("• Semester Exams")
    st.write("• Study Plans")
    st.write("• Timetables")
    st.write("• Motivation")
    st.write("• & Many More")

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show old messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
prompt = st.chat_input(
    "Ask me anything about studies or exams..."
)

if prompt:

    # Show user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    # Loading animation
    with st.spinner("EduBot is thinking..."):

        try:
            response = requests.post(
                "https://lugged-passing-candied.ngrok-free.dev/ask",
                json={"question": prompt},
                timeout=120
            ).json()["answer"]

        except Exception:
            response = (
                "⚠️ EduBot backend is not running.\n\n"
                "Please make sure your Google Colab notebook is running."
            )

    # Show bot response
    with st.chat_message("assistant"):
        st.markdown(response)

    # Save response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )



st.set_page_config(
    page_title="EduBot",
    page_icon="🎓",
    layout="centered"
)
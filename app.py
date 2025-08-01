import streamlit as st
import os
from main import get_csv_agent_executor  # Make sure this function returns a LangChain-style agent

# Page config
st.set_page_config(page_title="AskSheet Chatbot", page_icon="📊", layout="wide")

# Custom UI Styling
st.markdown("""
    <style>
    .main { background-color: #f5f5f5; }

    .stButton>button {
        background-color: #4CAF50;
        color: white;
    }

    .chat-message {
        padding: 10px 15px;
        border-radius: 18px;
        margin: 8px 0;
        max-width: 75%;
        word-wrap: break-word;
        white-space: pre-wrap;
        font-size: 16px;
        display: inline-block;
    }

    .user-container {
        display: flex;
        justify-content: flex-end;
    }

    .bot-container {
        display: flex;
        justify-content: flex-start;
    }

    .user-message {
        background-color: #daf8e3;
        color: #3c763d;
        text-align: right;
    }

    .bot-message {
        background-color: #e6f7ff;
        color: #1a73e8;
        text-align: left;
    }
    </style>
""", unsafe_allow_html=True)



# Init session
if "stage" not in st.session_state:
    st.session_state.stage = "upload"
    st.session_state.messages = []

# Sidebar for file upload and session control
with st.sidebar:
    st.title("📂 Upload Your Sheet")
    uploaded_file = st.file_uploader("Upload a CSV or Excel file", type=["csv", "xls", "xlsx"])

    if st.button("🔄 Clear Session"):
        file_path = st.session_state.get("file_path", None)
        if file_path and os.path.exists(file_path):
            os.remove(file_path)
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()

# === File upload section ===
if st.session_state.stage == "upload":
    if uploaded_file:
        file_path = f"uploaded_{uploaded_file.name}"
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        try:
            with st.spinner("Loading data and building agent..."):
                agent = get_csv_agent_executor(file_path)
            st.session_state.agent = agent
            st.session_state.file_path = file_path
            st.session_state.stage = "chat"
            st.session_state.messages.append(("bot", f"📊 File '{uploaded_file.name}' uploaded successfully. Ask your questions below."))
            st.rerun()
        except Exception as e:
            st.error(f"Error loading file: {e}")
    else:
        st.info("⬅️ Please upload a CSV or Excel file from the sidebar to begin.")

# === Chat UI ===
elif st.session_state.stage == "chat":
    st.title("🧠 AskSheet: Talk to Your Spreadsheet")
    st.caption("Ask questions about your uploaded data.")

    # Display chat
    for sender, msg in st.session_state.messages:
        if sender == "user":
            st.markdown(
                f"<div class='user-container'><div class='chat-message user-message'>🧑 <b>You:</b> {msg}</div></div>",
                unsafe_allow_html=True
            )
        else:
            st.markdown(
                f"<div class='bot-container'><div class='chat-message bot-message'>🤖 <b>Bot:</b> {msg}</div></div>",
                unsafe_allow_html=True
            )
            
    with st.form("chat_form", clear_on_submit=True):
        user_query = st.text_input("Ask a question about your spreadsheet:")
        submitted = st.form_submit_button("Send")

    if submitted and user_query:
        if user_query.lower().strip() == "exit":
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()
        else:
            st.session_state.messages.append(("user", user_query))
            try:
                response = st.session_state.agent.invoke(user_query)
                final_answer = response.get("output", "❌ Sorry, I couldn't understand that.")
                st.session_state.messages.append(("bot", final_answer))
            except Exception as e:
                st.session_state.messages.append(("bot", f"❌ Error: {str(e)}"))
            st.rerun()

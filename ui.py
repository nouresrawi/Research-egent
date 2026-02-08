import streamlit as st
import requests
import uuid

st.set_page_config(page_title="Misraj Research Agent", page_icon="🚀", layout="wide")

if "messages" not in st.session_state:
    st.session_state.messages = []
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

with st.sidebar:
    st.title("Settings")
    llm_provider = st.selectbox("LLM Provider", ["openrouter", "google"], index=0)
    search_provider = st.selectbox("Search Engine", ["serper", "duckduckgo"], index=0)
    if st.button("New Chat"):
        st.session_state.messages = []
        st.session_state.session_id = str(uuid.uuid4())
        st.rerun()

st.title("🔬 Misraj Research Agent")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if query := st.chat_input("What would you like to research today?"):
    st.session_state.messages.append({"role": "user", "content": query})
    with st.chat_message("user"):
        st.markdown(query)

    with st.chat_message("assistant"):
        with st.status(" Agent is thinking...", expanded=True) as status:
            try:
                payload = {
                    "query": query,
                    "chat_history": st.session_state.messages[:-1],
                    "llm_provider": llm_provider,
                    "search_provider": search_provider
                }
                response = requests.post("http://localhost:8080/research", json=payload, timeout=120)
                
                if response.status_code == 200:
                    report = response.json().get("report", "No report generated.")
                    status.update(label=" Research Complete!", state="complete", expanded=False)
                    st.markdown(report)
                    st.session_state.messages.append({"role": "assistant", "content": report})
                else:
                    status.update(label="API Error", state="error")
                    st.error(f"Error: {response.text}")
            except Exception as e:
                status.update(label="Connection Failed", state="error")
                st.error(f"Error: {str(e)}")
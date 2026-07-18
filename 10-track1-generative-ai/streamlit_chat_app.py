
import streamlit as st
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, AIMessage

st.set_page_config(page_title="AI/ML Expert Chat", page_icon="🤖")
st.title("Local LLM Chat (Ollama + Streamlit)")

if "messages" not in st.session_state:
    st.session_state.messages = []

llm = ChatOllama(model="qwen2.5:0.5b", temperature=0.3)

for msg in st.session_state.messages:
    role = "user" if isinstance(msg, HumanMessage) else "assistant"
    with st.chat_message(role):
        st.write(msg.content)

user_input = st.chat_input("Ask me anything...")
if user_input:
    st.session_state.messages.append(HumanMessage(content=user_input))
    with st.chat_message("user"):
        st.write(user_input)

    response = llm.invoke(st.session_state.messages)
    st.session_state.messages.append(AIMessage(content=response.content))
    with st.chat_message("assistant"):
        st.write(response.content)

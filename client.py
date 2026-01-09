import streamlit as st
from langchain_community.llms import Ollama
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

# Page Config
st.set_page_config(
    page_title="Multi-Language Code Assistant",
    page_icon="💻",
    layout="wide"
)

# ollama configuration
llm = Ollama(
    model="codellama:latest",
    temperature=0.2,
    num_predict=384,   
    top_k=40,
    top_p=0.9
)

# prompt define
prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You are CodeMate, a professional multi-language programming assistant. "
     "Never mention LLaMA or your underlying model. "
     "Respond concisely with correct code and brief explanation."),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{input}")
])

chain = prompt | llm

# Session State
if "chats" not in st.session_state:
    st.session_state.chats = {}

if "current_chat" not in st.session_state:
    st.session_state.current_chat = "New Chat"

if not st.session_state.chats:
    st.session_state.chats["New Chat"] = []

# Sidebar
with st.sidebar:
    st.header("💬 Code Chats")

    new_chat_title = st.text_input("New Chat Title")
    if st.button("➕ Start New Chat") and new_chat_title.strip():
        if new_chat_title not in st.session_state.chats:
            st.session_state.chats[new_chat_title] = []
            st.session_state.current_chat = new_chat_title
            st.rerun()

    chat_titles = list(st.session_state.chats.keys())
    selected = st.selectbox(
        "Switch Chat",
        chat_titles,
        index=chat_titles.index(st.session_state.current_chat)
    )
    if selected != st.session_state.current_chat:
        st.session_state.current_chat = selected
        st.rerun()

    if st.button("🗑️ Clear Current Chat"):
        st.session_state.chats[st.session_state.current_chat] = []
        st.rerun()

    st.divider()

    msgs = st.session_state.chats.get(st.session_state.current_chat, [])
    if msgs:
        with st.expander("📜 Chat History"):
            for msg in msgs[-10:]:
                icon = "👤" if isinstance(msg, HumanMessage) else "🤖"
                preview = msg.content[:50] + "..." if len(msg.content) > 50 else msg.content
                st.caption(f"{icon} {preview}")
    else:
        st.info("Start coding to see history")

# Main Area
current_messages = st.session_state.chats[st.session_state.current_chat]

st.title(f"💻 {st.session_state.current_chat}")
st.caption("Powered by Streamlit • LangChain • Ollama")

for msg in current_messages:
    role = "user" if isinstance(msg, HumanMessage) else "assistant"
    avatar = "👤" if role == "user" else "🤖"
    with st.chat_message(role, avatar=avatar):
        st.write(msg.content)

# User Input
if user_input := st.chat_input("Ask anything (any programming language)..."):
    current_messages.append(HumanMessage(content=user_input))

    with st.chat_message("assistant", avatar="🤖"):
        with st.spinner("Generating response..."):
            response = chain.invoke({
                "input": user_input,
                "chat_history": current_messages[-6:-1]  #  trimmed
            })

        st.write(response)
        current_messages.append(AIMessage(content=response))

    st.session_state.chats[st.session_state.current_chat] = current_messages
    st.rerun()

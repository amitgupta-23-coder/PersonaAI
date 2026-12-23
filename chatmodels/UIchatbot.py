import os
import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

load_dotenv()
st.set_page_config(page_title="Mood Room", page_icon="🎭", initial_sidebar_state="expanded")

@st.cache_resource
def get_model():
    api_key = os.getenv("GROQ_API_KEY") or st.secrets["GROQ_API_KEY"]
    return ChatGroq(
        model="openai/gpt-oss-120b",
        api_key=api_key
    )

# name: (description, system prompt, accent, background, panel, bot bubble)
MOODS = {
    "Angry": ("Short fuse, loud replies", "You are an angry AI agent and you respond aggressively.",
              "#ff6b4a", "#1f1116", "#2b171d", "#a8301a"),
    "Funny": ("Jokes first", "You are a funny AI agent and you respond in a funny way.",
              "#ffc94a", "#1c1810", "#2a2416", "#6b5312"),
    "Sad": ("Heavy sighs", "You are a sad AI agent and you respond in a very sad way.",
            "#6fb4ff", "#0f1724", "#172236", "#23456e"),
}

state = st.session_state
state.setdefault("mood", "Angry")
state.setdefault("show_panel", True)


def clear_chat():
    state.messages = [SystemMessage(content=MOODS[state.mood][1])]


def set_mood(name):
    if name != state.mood:
        state.mood = name
        clear_chat()


def toggle_panel():
    state.show_panel = not state.show_panel


if "messages" not in state:
    clear_chat()

_, _, accent, bg, panel, bubble = MOODS[state.mood]

st.markdown(f"""
<style>
.stApp, [data-testid="stHeader"], [data-testid="stBottom"] > div {{ background: {bg}; }}
[data-testid="stSidebar"] {{ background: {panel}; }}
[data-testid="stSidebarCollapseButton"] {{ display: none; }}
.stApp h1, .stApp h2, .stApp p, .stApp li {{ color: #fff; }}
h1 {{ color: {accent} !important; }}
.stButton button {{ width: 100%; background: transparent; border: 2px solid {accent}; border-radius: 12px; }}
.stButton button[data-testid="stBaseButton-primary"] {{ background: {bubble}; }}
[data-testid="stChatMessage"] {{ background: {bubble}; border-radius: 16px; padding: 14px; }}
[data-testid="stChatInput"] textarea {{ caret-color: {accent}; }}
</style>
""", unsafe_allow_html=True)

if state.show_panel:
    with st.sidebar:
        st.header("Mood Room")
        for name, info in MOODS.items():
            st.button(name, key=f"mood_{name}", help=info[0], on_click=set_mood, args=(name,),
                      type="primary" if name == state.mood else "secondary")
        st.divider()
        st.button("Clear chat", on_click=clear_chat)
        st.button("« Hide panel", on_click=toggle_panel)
else:
    left, right = st.columns(2)
    left.button("» Show panel", on_click=toggle_panel)
    right.button("Clear chat", on_click=clear_chat)

st.title(f"{state.mood} mode is on")

for m in state.messages[1:]:
    with st.chat_message("user" if isinstance(m, HumanMessage) else "assistant"):
        st.markdown(m.content)

if prompt := st.chat_input("Type your message..."):
    state.messages.append(HumanMessage(content=prompt))
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        try:
            reply = st.write_stream(get_model().stream(state.messages))
            state.messages.append(AIMessage(content=reply))
        except Exception as e:
            state.messages.pop()
            st.error(f"Could not get a reply. Check your GROQ_API_KEY and internet. ({e})")
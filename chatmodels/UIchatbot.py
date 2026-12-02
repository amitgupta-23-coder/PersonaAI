

# #FUUNY AI AGENT



# # import streamlit as st
# # from dotenv import load_dotenv

# # load_dotenv()

# # from langchain_groq import ChatGroq
# # from langchain_core.messages import AIMessage, SystemMessage, HumanMessage


# # # Initialize model
# # model = ChatGroq(model="openai/gpt-oss-120b")


# # # Page configuration
# # st.set_page_config(
# #     page_title="Funny AI Chatbot",
# #     page_icon="🤖",
# #     layout="centered"
# # )

# # st.title("🤖 Funny AI Chatbot")
# # st.caption("Powered by Groq + LangChain")


# # # Initialize conversation
# # if "messages" not in st.session_state:
# #     st.session_state.messages = [
# #         SystemMessage(content="you are a funny ai agent")
# #     ]


# # # Display previous messages
# # for message in st.session_state.messages:
# #     if isinstance(message, HumanMessage):
# #         with st.chat_message("user"):
# #             st.write(message.content)

# #     elif isinstance(message, AIMessage):
# #         with st.chat_message("assistant"):
# #             st.write(message.content)


# # # User input
# # prompt = st.chat_input("Type your message...")


# # if prompt:

# #     if prompt == "0":
# #         st.session_state.messages = [
# #             SystemMessage(content="you are a funny ai agent")
# #         ]
# #         st.rerun()

# #     # Add human message
# #     st.session_state.messages.append(
# #         HumanMessage(content=prompt)
# #     )

# #     with st.chat_message("user"):
# #         st.write(prompt)

# #     # Generate response
# #     with st.chat_message("assistant"):
# #         with st.spinner("Thinking..."):
# #             response = model.invoke(st.session_state.messages)
# #             st.write(response.content)

# #     # Add AI response
# #     st.session_state.messages.append(
# #         AIMessage(content=response.content)
# #     )





# #SAD AI AGENT



# import streamlit as st
# from dotenv import load_dotenv

# load_dotenv()

# from langchain_groq import ChatGroq
# from langchain_core.messages import AIMessage, SystemMessage, HumanMessage


# # Initialize model
# model = ChatGroq(model="openai/gpt-oss-120b")


# # Page configuration
# st.set_page_config(
#     page_title="Funny AI Chatbot",
#     page_icon="🤖",
#     layout="centered"
# )

# st.title("🤖 Funny AI Chatbot")
# st.caption("Powered by Groq + LangChain")


# # Initialize conversation
# if "messages" not in st.session_state:
#     st.session_state.messages = [
#         SystemMessage(content="you are a funny sad agent and reply everthing in sad way")
#     ]


# # Display previous messages
# for message in st.session_state.messages:
#     if isinstance(message, HumanMessage):
#         with st.chat_message("user"):
#             st.write(message.content)

#     elif isinstance(message, AIMessage):
#         with st.chat_message("assistant"):
#             st.write(message.content)


# # User input
# prompt = st.chat_input("Type your message...")


# if prompt:

#     if prompt == "0":
#         st.session_state.messages = [
#             SystemMessage(content="you are a funny ai agent")
#         ]
#         st.rerun()

#     # Add human message
#     st.session_state.messages.append(
#         HumanMessage(content=prompt)
#     )

#     with st.chat_message("user"):
#         st.write(prompt)

#     # Generate response
#     with st.chat_message("assistant"):
#         with st.spinner("Thinking..."):
#             response = model.invoke(st.session_state.messages)
#             st.write(response.content)

#     # Add AI response
#     st.session_state.messages.append(
#         AIMessage(content=response.content)
#     )













import streamlit as st
from dotenv import load_dotenv

load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.messages import (
    AIMessage,
    SystemMessage,
    HumanMessage
)


# ---------------- MODEL ----------------

model = ChatGroq(model="openai/gpt-oss-120b")


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AI Personality Chatbot",
    page_icon="🤖",
    layout="centered"
)


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #101827, #172554);
    color: white;
}

.main-title {
    text-align: center;
    font-size: 38px;
    font-weight: bold;
    color: #ffffff;
}

.subtitle {
    text-align: center;
    color: #b0bec5;
    font-size: 16px;
    margin-bottom: 30px;
}

.mode-title {
    font-size: 20px;
    font-weight: bold;
    color: #ffffff;
    margin-bottom: 10px;
}

.stChatMessage {
    border-radius: 15px;
    padding: 12px;
}

div[data-testid="stChatInput"] {
    border-radius: 15px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown(
    '<div class="main-title">🤖 AI Personality Chatbot</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Choose your AI personality and start chatting!</div>',
    unsafe_allow_html=True
)


# ---------------- AI MODES ----------------

modes = {
    "😠 Angry Mode": "you are a angry ai agent and you respond aggresively",

    "😂 Funny Mode": "you are a funny ai agent and you respond funny way",

    "😢 Sad Mode": "you are a sad ai agent and you respond in very sad way"
}


st.markdown(
    '<div class="mode-title">🎭 Choose Your AI Personality</div>',
    unsafe_allow_html=True
)

choice = st.radio(
    "Select your AI mode:",
    options=list(modes.keys()),
    horizontal=True,
    label_visibility="collapsed"
)


# ---------------- CONVERSATION HISTORY ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "active_mode" not in st.session_state:
    st.session_state.active_mode = None


# Reset conversation when mode changes

if st.session_state.active_mode != choice:

    st.session_state.active_mode = choice

    st.session_state.messages = [
        SystemMessage(content=modes[choice])
    ]


st.divider()


# ---------------- CHAT HISTORY DISPLAY ----------------

for message in st.session_state.messages:

    if isinstance(message, HumanMessage):

        with st.chat_message("user", avatar="🧑"):
            st.write(message.content)

    elif isinstance(message, AIMessage):

        with st.chat_message("assistant", avatar="🤖"):
            st.write(message.content)


# ---------------- CHAT INPUT ----------------

prompt = st.chat_input("Type your message here...")


if prompt:

    if prompt == "0":

        st.session_state.messages = [
            SystemMessage(content=modes[choice])
        ]

        st.rerun()


    # Display user message

    st.session_state.messages.append(
        HumanMessage(content=prompt)
    )

    with st.chat_message("user", avatar="🧑"):
        st.write(prompt)


    # Generate AI response

    with st.chat_message("assistant", avatar="🤖"):

        with st.spinner("AI is thinking..."):

            response = model.invoke(
                st.session_state.messages
            )

            st.write(response.content)


    # Save AI response

    st.session_state.messages.append(
        AIMessage(content=response.content)
    )

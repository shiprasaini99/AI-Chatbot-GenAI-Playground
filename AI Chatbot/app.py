from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from langchain.chat_models import init_chat_model
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

chat = init_chat_model("openai/gpt-oss-120b",
    model_provider="groq", max_tokens=500, temperature=0.7)

MODES = {
    "Funny AI": "You are a funny AI assistant",
    "Sad AI": "You are a sad AI assistant",
    "Angry AI": "You are an angry AI assistant",
}

st.title("AI Chatbot")

# Streamlit reruns the script on every input, so keep the chat in session state
if "messages" not in st.session_state:
    st.session_state.messages = []
    st.session_state.usage = []  # token usage for each bot reply
    st.session_state.ended = False

# The mode is chosen once, then locked for the rest of the chat
mode = st.radio(
    "Choose your AI mode",
    list(MODES),
    index=None,
    key="mode",
    disabled=bool(st.session_state.messages),
)

if mode and not st.session_state.messages:
    st.session_state.messages = [SystemMessage(content=MODES[mode])]
    st.rerun()


def show_usage(usage):
    st.caption(
        f"Input Tokens: {usage['input_tokens']} | "
        f"Output Tokens: {usage['output_tokens']} | "
        f"Total Tokens: {usage['total_tokens']}"
    )


# Show the conversation so far
reply_number = 0
for message in st.session_state.messages:
    if isinstance(message, HumanMessage):
        with st.chat_message("user"):
            st.markdown(message.content)
    elif isinstance(message, AIMessage):
        with st.chat_message("assistant"):
            st.markdown(message.content)
            show_usage(st.session_state.usage[reply_number])
        reply_number += 1

prompt = st.chat_input(
    "You:",
    disabled=not st.session_state.messages or st.session_state.ended,
)

if prompt:
    st.session_state.messages.append(HumanMessage(content=prompt))

    if prompt.lower() == "exit":
        st.session_state.ended = True
        st.rerun()

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        response = chat.invoke(st.session_state.messages)
        st.markdown(response.content)
        show_usage(response.usage_metadata)

    st.session_state.messages.append(AIMessage(content=response.content))
    st.session_state.usage.append(response.usage_metadata)

# After "exit", show the full message list
if st.session_state.ended:
    st.code(str(st.session_state.messages), language=None, wrap_lines=True)

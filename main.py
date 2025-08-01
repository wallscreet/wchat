import streamlit as st
from src.clients import XAIClient
from src.models import Message, Turn, Conversation
from uuid import uuid4


client = XAIClient()


if "model" not in st.session_state:
    st.session_state["model"] = "grok-3-mini"
if "messages" not in st.session_state:
    st.session_state.messages = []

st.header(f"{st.session_state['model']} Chat 🚀")

with st.sidebar.popover(label="", icon="⚙️"):
    st.session_state["model"] = st.selectbox("Select a model", ["grok-3-mini", "grok-4-0709"])

st.sidebar.subheader("Conversations:")

for message in st.session_state.messages:
    with st.chat_message(message.role):
        st.markdown(message.speaker)
        st.markdown(message.content)

if prompt := st.chat_input("Chat with the model"):
    request_msg = Message(
        uuid=uuid4(), 
        role="user", 
        speaker="John", 
        content=prompt
    )

    st.session_state.messages.append(request_msg)

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        response = st.write_stream(
            client.stream_response(
                messages=[
                    {"role": request_msg.role, "content": request_msg.content}
                    for m in st.session_state.messages
                ],
                model=st.session_state["model"]
            )
        )
    
    response_msg = Message(
        uuid=uuid4(), 
        role="assistant", 
        speaker="Grok", 
        content=response
    )

    conversation_turn = Turn(
        uuid=uuid4(),
        request=request_msg,
        response=response_msg
    )

    st.session_state.messages.append(response_msg)
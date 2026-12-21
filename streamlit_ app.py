import streamlit as st
from groq import Groq

client = Groq(api_key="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")

st.title("GPT Agent 🤖")

# 1. Yaadash banai - agar pehle se nahi hai to
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "Tum Mera Pehla AI Agent ho. Tum Roman Urdu me jawab dete ho. Tum pichli baaton ko yaad rakhte ho."}
    ]

# 2. Pichli chat screen pe dikhao
for msg in st.session_state.messages:
    if msg["role"] != "system":
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

# 3. Naya sawal lo
sawal = st.chat_input("Tumhara Sawal:")

if sawal:
    # User ka sawal yaadash me daalo
    st.session_state.messages.append({"role": "user", "content": sawal})
    with st.chat_message("user"):
        st.write(sawal)

    # 4. Poori yaadash ke saath jawab mango
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=st.session_state.messages
    )
    jawab = response.choices[0].message.content

    # Agent ka jawab bhi yaadash me daalo
    st.session_state.messages.append({"role": "assistant", "content": jawab})
    with st.chat_message("assistant"):
        st.write(jawab)
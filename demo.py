import streamlit as st
import google.generativeai as genai

# إعداد جيميناي
genai.configure(api_key="AIzaSyBrk7hO-XL-MSTlFk2fRr3ieiK_5cxLRUo")
model = genai.GenerativeModel('gemini-1.5-flash')

st.title("الشات بوت الذكي 🚀")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("اسأل أي حاجة..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        response = model.generate_content(prompt)
        with st.chat_message("assistant"):
            st.markdown(response.text)
        st.session_state.messages.append({"role": "assistant", "content": response.text})
    except Exception as e:
        st.error(f"Error: {e}")

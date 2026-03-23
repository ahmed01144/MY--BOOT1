import streamlit as st
import google.generativeai as genai

# إعداد الجمالي (Gemini)
genai.configure(api_key="AIzaSyBrk7hO-XL-MSTlFk2fRr3ieiK_5cxLRUo")
model = genai.GenerativeModel('gemini-1.5-flash-latest')

st.set_page_config(page_title="Gemini Chatbot", page_icon="🤖")
st.title("الشات بوت الذكي 🚀")

# ذاكرة الشات
if "messages" not in st.session_state:
    st.session_state.messages = []

# عرض المحادثة
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# إدخال المستخدم
if prompt := st.chat_input("اسأل أي حاجة..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # طلب الرد من جيميناي
    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        full_response = ""
        
        try:
            # إرسال التاريخ بالكامل عشان يفتكر الكلام (Context)
            chat = model.start_chat(history=[])
            response = model.generate_content(prompt)
            full_response = response.text
            response_placeholder.markdown(full_response)
        except Exception as e:
            full_response = "حصلت مشكلة في الاتصال، جرب تاني."
            st.error(f"Error: {e}")
            
    st.session_state.messages.append({"role": "assistant", "content": full_response})
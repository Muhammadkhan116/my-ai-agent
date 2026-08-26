
import streamlit as st

st.set_page_config(page_title="Personal AI Agent", layout="wide")

st.title("🎬 AI Content Generator")

# API Key input in Sidebar
st.sidebar.header("🔑 API Settings")
openai_key = st.sidebar.text_input("OpenAI API Key", type="password")

if openai_key:
    st.sidebar.success("API Key شامل ہو گئی!")

st.header("1. اسکرپٹ تیار کریں")
user_idea = st.text_input("اپنا آئیڈیا لکھیں:")

if st.button("اسکرپٹ بنائیں"):
    if not openai_key:
        st.error("براہِ کرم پہلے سائیڈ بار میں API Key درج کریں۔")
    elif user_idea:
        st.info("آپ کی اسکرپٹ تیار کی جا رہی ہے...")
        st.success(f"آئیڈیا: '{user_idea}' پر مبنی اسکرپٹ یہاں نظر آئے گی۔")

st.header("2. ویڈیو جنریٹ کریں (Google Veo)")
video_prompt = st.text_input("ویڈیو کا پرامپٹ لکھیں:")

if st.button("ویڈیو بنائیں"):
    st.warning("⚠️ مفت کریڈٹس ختم ہو چکے ہیں! مزید ویڈیوز بنانے کے لیے پلان اپ گریڈ کریں۔")
    st.markdown("[👉 $5 Basic Plan خریدیں](#)")

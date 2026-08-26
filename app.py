import streamlit as st
from google import genai

st.set_page_config(page_title="Personal AI Agent", layout="wide")

st.title("🎬 AI Content Generator")

# API Key input in Sidebar
st.sidebar.header("🔑 API Settings")
gemini_key = st.sidebar.text_input("Google Gemini API Key", type="password")

if gemini_key:
    st.sidebar.success("Gemini API Key شامل ہو گئی!")

st.header("1. اسکرپٹ تیار اور ایڈٹ کریں")
user_idea = st.text_input("اپنا آئیڈیا لکھیں:", value="Create cartoon which is swimming in pool")

if st.button("اسکرپٹ بنائیں"):
    if not gemini_key:
        st.error("براہِ کرم پہلے سائیڈ بار میں Gemini API Key درج کریں۔")
    elif user_idea:
        try:
            client = genai.Client(api_key=gemini_key)
            with st.spinner("آپ کی اسکرپٹ تیار کی جا رہی ہے..."):
                response = client.models.generate_content(
                    model="gemini-3.6-flash",
                    contents=f"Write a detailed cartoon script with scenes and dialogues for: {user_idea}"
                )
                st.session_state["script_text"] = response.text
        except Exception as e:
            st.error(f"ایرور: {e}")

# ایڈیٹیبل اسکرپٹ باکس
if "script_text" in st.session_state:
    st.subheader("📝 آپ کی تیار شدہ اسکرپٹ (آپ یہاں ترمیم کر سکتے ہیں):")
    updated_script = st.text_area(
        label="ڈائیلاگ یا سین تبدیل کرنے کے لیے نیچے ایڈٹ کریں:",
        value=st.session_state["script_text"],
        height=300
    )

st.markdown("---")

st.header("2. ویڈیو جنریٹ کریں (Google Veo)")
video_prompt = st.text_input("ویڈیو کا پرامپٹ لکھیں:")

if st.button("ویڈیو بنائیں"):
    st.warning("⚠️ مفت کریڈٹس ختم ہو چکے ہیں! مزید ویڈیوز بنانے کے لیے پلان اپ گریڈ کریں۔")
    st.markdown("[👉 $5 Basic Plan خریدیں](#)")

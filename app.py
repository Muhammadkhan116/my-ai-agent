import streamlit as st
import urllib.parse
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

st.header("2. AI visual Scene جنریٹ کریں")
video_prompt = st.text_input("ویڈیو/سین کا سادہ پرامپٹ لکھیں (صرف انگریزی الفاظ):", value="A cute cartoon character swimming in a pool, 3d animation")

if st.button("سین کا وژول بنائیں"):
    if video_prompt:
        with st.spinner("تصویر/سین جنریٹ ہو رہا ہے..."):
            # URL کو بالکل صحیح فارمیٹ میں ڈھالنے کا طریقہ
            clean_prompt = urllib.parse.quote(video_prompt)
            image_url = f"https://image.pollinations.ai/prompt/{clean_prompt}?width=1280&height=720&nologo=true"
            
            st.success("🎉 آپ کا سین تیار ہے!")
            st.image(image_url, caption="Generated Scene Visual", use_column_width=True)
    else:
        st.error("براہِ کرم پہلے سادہ پرامپٹ لکھیں۔")


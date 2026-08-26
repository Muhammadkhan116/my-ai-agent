import streamlit as st
import openai

st.set_page_config(page_title="Personal AI Agent", layout="wide")

st.title("🎬 AI Content Generator")

# API Key input in Sidebar
st.sidebar.header("🔑 API Settings")
openai_key = st.sidebar.text_input("OpenAI API Key", type="password")

if openai_key:
    st.sidebar.success("API Key شامل ہو گئی!")

st.header("1. اسکرپٹ تیار اور ایڈٹ کریں")
user_idea = st.text_input("اپنا آئیڈیا لکھیں:", value="Create cartoon which is swimming in pool")

if st.button("اسکرپٹ بنائیں"):
    if not openai_key:
        st.error("براہِ کرم پہلے سائیڈ بار میں API Key درج کریں۔")
    elif user_idea:
        try:
            client = openai.OpenAI(api_key=openai_key)
            with st.spinner("آپ کی اسکرپٹ تیار کی جا رہی ہے..."):
                response = client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {"role": "system", "content": "You are a professional video script writer. Write a detailed video script with character audio/dialogues, scene descriptions, and visual instructions."},
                        {"role": "user", "content": user_idea}
                    ]
                )
                generated_script = response.choices[0].message.content
                st.session_state["script_text"] = generated_script
        except Exception as e:
            st.error(f"ایرور: {e}")

# اگر اسکرپٹ بن چکی ہے تو اسے ایڈیٹیبل باکس میں دکھائیں
if "script_text" in st.session_state:
    st.subheader("📝 آپ کی تیار شدہ اسکرپٹ (آپ یہاں کچھ بھی ایڈٹ کر سکتے ہیں):")
    
    # ٹیکسٹ ایریا جس میں یوزر اسکرپٹ ایڈٹ کر سکتا ہے
    updated_script = st.text_area(
        label="ڈائیلاگ یا سین تبدیل کرنے کے لیے نیچے ترمیم کریں:",
        value=st.session_state["script_text"],
        height=300
    )
    
    st.success("💡 اگر کوئی ڈائیلاگ غلط ہے تو اوپر والے خانے میں کلک کر کے خود ٹھیک کر لیں!")

st.markdown("---")

st.header("2. ویڈیو جنریٹ کریں (Google Veo)")
video_prompt = st.text_input("ویڈیو کا پرامپٹ لکھیں:")

if st.button("ویڈیو بنائیں"):
    st.warning("⚠️ مفت کریڈٹس ختم ہو چکے ہیں! مزید ویڈیوز بنانے کے لیے پلان اپ گریڈ کریں۔")
    st.markdown("[👉 $5 Basic Plan خریدیں](#)")

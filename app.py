import streamlit as st
from deep_translator import GoogleTranslator

st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌍",
    layout="wide"
)

# CSS Styling
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f172a, #1e293b, #111827);
    color: white;
}

.title {
    text-align: center;
    font-size: 55px;
    font-weight: 800;
    color: white;
    margin-top: 20px;
}

.subtitle {
    text-align: center;
    font-size: 20px;
    color: #cbd5e1;
    margin-bottom: 35px;
}

.result-box {
    background-color: #0f172a;
    padding: 28px 30px;
    border-radius: 15px;
    border-left: 5px solid #38bdf8;
    font-size: 20px;
    line-height: 1.8;
    color: white;
    margin-top: 15px;
    margin-bottom: 30px;
    min-height: 80px;
    overflow-wrap: break-word;
}

.meaning-box {
    background-color: #1e293b;
    padding: 22px 28px;
    border-radius: 15px;
    border-left: 5px solid #22c55e;
    font-size: 18px;
    line-height: 1.7;
    color: #f8fafc;
    margin-top: 15px;
    margin-bottom: 30px;
    overflow-wrap: break-word;
}
            
div.stButton > button {
    background: linear-gradient(90deg, #2563eb, #9333ea);
    color: white;
    border-radius: 12px;
    padding: 12px 30px;
    font-size: 18px;
    font-weight: bold;
    border: none;
}

div.stButton > button:hover {
    background: linear-gradient(90deg, #9333ea, #2563eb);
    color: white;
    transform: scale(1.03);
}

textarea {
    border-radius: 15px !important;
    font-size: 18px !important;
}

.footer {
    text-align: center;
    color: #94a3b8;
    margin-top: 35px;
}
            
div.stDownloadButton {
    margin-top: 20px;
}
            
</style>
""", unsafe_allow_html=True)

# Header
st.markdown(
    "<div class='title'>🌍 Language Translation Tool</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>Translate text instantly across multiple languages using AI-powered translation.</div>",
    unsafe_allow_html=True
)

# Supported languages
languages = GoogleTranslator().get_supported_languages(as_dict=True)
language_names = sorted(languages.keys())

# Text input
st.markdown("### ✍️ Enter Text")

text = st.text_area(
    "Enter text to translate",
    placeholder="Type your text here...",
    height=80,
    label_visibility="collapsed"
)

# Language selection
col1, col2 = st.columns(2)

with col1:
    source_language = st.selectbox(
        "🌐 Source Language",
        language_names,
        index=language_names.index("english")
    )

with col2:
    target_language = st.selectbox(
        "🎯 Target Language",
        language_names,
        index=language_names.index("hindi")
    )

# Meaning language selection
meaning_language = st.selectbox(
    "📖 Select Language for Meaning / Description",
    language_names,
    index=language_names.index("english")
)

# Translate button
translate = st.button("Translate Now 🚀")

# Translation logic
if translate:
    if text.strip() == "":
        st.warning("⚠️ Please enter text first.")

    elif source_language == target_language:
        st.warning("⚠️ Source and target language cannot be same.")

    else:
        try:
            # Main translation
            translated_text = GoogleTranslator(
                source=source_language,
                target=target_language
            ).translate(text)

            st.markdown("### ✅ Translated Text")

            st.markdown(
                f"<div class='result-box'>{translated_text}</div>",
                unsafe_allow_html=True
            )

            # Meaning / Description Translation
            meaning_translation = GoogleTranslator(
                source=target_language,
                target=meaning_language
            ).translate(translated_text)

            st.markdown(
                f"### 📖 Meaning / Description in {meaning_language.title()}"
            )

            st.markdown(
                f"<div class='meaning-box'>{meaning_translation}</div>",
                unsafe_allow_html=True
            )

            # Download translation
            st.download_button(
                "📥 Download Translation",
                translated_text,
                file_name="translated_text.txt"
            )

        except Exception as e:
            st.error("❌ Translation failed. Please check your internet connection and try again.")
            st.write(e)

# Footer
st.markdown("---")
st.markdown(
    "<p class='footer'>Developed by <b>Anusha Syed</b> | CodeAlpha Artificial Intelligence Internship</p>",
    unsafe_allow_html=True
)
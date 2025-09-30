import streamlit as st
from deep_translator import GoogleTranslator

# Supported languages by deep-translator
languages = GoogleTranslator().get_supported_languages(as_dict=True)

# Function to translate
def change(text="type", src="english", dest="hindi"):
    translated = GoogleTranslator(source=src, target=dest).translate(text)
    return translated

# Streamlit UI
st.set_page_config(page_title="Translator", page_icon="🌍", layout="centered")

st.title("🌍 Language Translator")

# Input text
text = st.text_area("Enter text to translate:")

# Dropdowns for languages
src = st.selectbox("Source Language", list(languages.keys()), index=list(languages.keys()).index("english"))
dest = st.selectbox("Destination Language", list(languages.keys()), index=list(languages.keys()).index("hindi"))

# Translate button
if st.button("Translate"):
    if text.strip():
        try:
            translated_text = change(text=text, src=src, dest=dest)
            st.success(f"**Translated Text ({dest.capitalize()}):**\n\n{translated_text}")
        except Exception as e:
            st.error(f"⚠️ Error: {e}")
    else:
        st.warning("⚠️ Please enter some text to translate.")



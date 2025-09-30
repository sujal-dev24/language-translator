🌍 Language Translator
A simple Streamlit web app for translating text between multiple languages using the deep-translator library.

This project provides a clean UI where users can:

Enter text in one language

Select a source and target language

Instantly get the translated text

🚀 Features
Built with Streamlit for an interactive web interface

Uses GoogleTranslator from deep-translator for reliable translations

Supports a wide range of languages

Error handling with user-friendly messages

📂 Project Structure
├── LICENSE            # License file
├── README.md          # Project documentation
└── google-trans.py    # Main application script

⚙️ Installation & Setup
1. Clone the repository
   git clone https://github.com/sujal-dev24/language-translator.git
   cd language-translator
2. Create a virtual environment (recommended)
   python -m venv venv
   source venv/bin/activate   # On macOS/Linux
   venv\Scripts\activate      # On Windows
3. Install dependencies
   pip install -r requirements.txt
 If you don’t have a requirements.txt, install manually:
   pip install streamlit deep-translator
   
▶️ Usage
Run the Streamlit app:
streamlit run google-trans.py
Then open the provided local URL (usually http://localhost:8501) in your browser.

🖥️ How It Works
Enter text in the input box

1. Select the source language (default: English)
2. Select the destination language (default: Hindi)
3. Click Translate
4. The translated text will appear below

📸 Example
Input: Hello, how are you?
Source: English
Destination: Hindi
Output: नमस्ते, आप कैसे हैं?

🛠️ Requirements
Python 3.8+
Streamlit=
deep-translator

📜 License
This project is licensed under the MIT License. See the LICENSE file for details.

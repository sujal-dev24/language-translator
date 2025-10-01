# Translator App (Streamlit + deep-translator)

A small Streamlit application that uses the `deep-translator` package's `GoogleTranslator` to translate text between supported languages.

This repository contains a single script, `google-trans.py`, which provides a simple web UI where you can enter text, choose source and destination languages, and get translated output.

## Features

- Simple, minimal Streamlit interface.
- Uses `deep-translator`'s `GoogleTranslator` for translations.
- Dropdowns are automatically populated with languages supported by `deep-translator`.
- Error handling: translation errors are shown in the UI.

## Requirements

- Python 3.8 or newer
- Packages:
  - streamlit
  - deep-translator

## Quick start (Windows / PowerShell)

Open PowerShell in the project folder (where `google-trans.py` lives) and run:

```powershell
# create a virtual environment
python -m venv .venv

# activate the venv (PowerShell)
.\.venv\Scripts\Activate.ps1

# upgrade pip and install dependencies
python -m pip install --upgrade pip

# Preferred: install from the included requirements file
pip install -r requirements.txt

# (Alternative) install packages individually
# pip install streamlit deep-translator

# run the Streamlit app
streamlit run google-trans.py
```

This will open a local Streamlit server (usually http://localhost:8501) where you can use the translator UI.

## Usage

1. Enter the text you want to translate in the text area.
2. Select the source language from the "Source Language" dropdown (defaults to English).
3. Select the destination language from the "Destination Language" dropdown (defaults to Hindi).
4. Click the "Translate" button. The translated text will appear below if successful.

## Notes

- The list of supported languages comes from `deep-translator`'s `GoogleTranslator().get_supported_languages(as_dict=True)` call. If you need a specific language not available, check the `deep-translator` docs.
- Translation failures or API-related errors will be displayed in the Streamlit app as error messages.
- This script is intentionally minimal and intended as a simple demo. For production use, consider adding input validation, rate limiting, caching, and tests.

## Files

- `google-trans.py` — main Streamlit app and translator logic.
- `LICENSE` — project license.

## License

See the `LICENSE` file in the repository root.
# Language-Translator
# language-translator
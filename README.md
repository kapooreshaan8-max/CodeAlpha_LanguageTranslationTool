# AI Language Translation Tool
CodeAlpha Artificial Intelligence Internship — Task 1

A Streamlit application supporting 19 languages, automatic source detection, translation, copying, text download and optional speech playback.

## Run on macOS
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
Open http://localhost:8501.

## Limitations
Internet access is required. deep-translator uses an unofficial Google Translate wrapper, not the official Google Cloud API. Availability and accuracy depend on the service. Audio support varies by language. Text is sent to external services; avoid confidential information.

## Developer
Eshaan Kapoor

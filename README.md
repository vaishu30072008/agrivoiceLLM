# AGRI VOICE - English, Tamil and Hindi

A beginner-friendly farming Q&A web app using FastAPI and the Gemini API.

## 1. Requirements
- Python 3.10 or newer
- VS Code
- A Gemini API key from Google AI Studio

## 2. Open the project
Extract the ZIP, then open the extracted `AGRI_VOICE_AQ_English_Tamil_Hindi` folder in VS Code.

## 3. Create a virtual environment (Windows PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, open Command Prompt and use:
```bat
.venv\Scripts\activate.bat
```

## 4. Install packages
```bash
pip install -r requirements.txt
```

## 5. Add your API key
- Rename `.env.example` to `.env`.
- Open `.env`.
- Replace `PASTE_YOUR_NEW_KEY_HERE` with your NEW key.
- Do not share the key in chats, screenshots, GitHub, or frontend JavaScript.
- Do not include quotation marks around the key.

## 6. Run
```bash
uvicorn main:app --reload
```
Open `http://127.0.0.1:8000` in your browser.

## 7. Stop
Press `Ctrl + C` in the VS Code terminal.

## Notes
- The backend sends the key using the `x-goog-api-key` HTTP header.
- If the selected model is unavailable to your account, change `GEMINI_MODEL` in `.env` to a model listed as available in your AI Studio account.
- Browser speech recognition and speech synthesis support depends on your browser and device.
- This is an educational information assistant, not a substitute for a local agricultural expert.

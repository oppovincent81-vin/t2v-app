# Text to Video App

Simple text-to-video generator using **Wan 2.1 1.3B** via HuggingFace Inference API.

- **Backend**: FastAPI (Python)
- **Frontend**: Expo (React Native — runs on iOS, Android, Web)

---

## Setup on GitHub Codespaces

### 1. Open in Codespaces
Push this repo to GitHub, then click **Code → Codespaces → Create codespace**.

### 2. Add your HuggingFace token
When prompted for secrets, enter your `HF_TOKEN`.  
Get one at: https://huggingface.co/settings/tokens (needs **Inference** permission)

Or set it manually in the terminal:
```bash
export HF_TOKEN=hf_your_token_here
```

### 3. Start the backend
```bash
cd backend
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

### 4. Start the frontend
Open a second terminal:
```bash
cd frontend

# For web (easiest in Codespaces):
EXPO_PUBLIC_API_URL=https://<your-codespace-name>-8000.app.github.dev npx expo start --web

# Or just for local testing:
EXPO_PUBLIC_API_URL=http://localhost:8000 npx expo start --web
```

> **Tip**: In Codespaces, port 8000 gets a public HTTPS URL. Copy it from the **Ports** tab and set it as `EXPO_PUBLIC_API_URL`.

---

## Project Structure

```
t2v-app/
├── .devcontainer/
│   └── devcontainer.json    # Codespaces config
├── backend/
│   ├── main.py              # FastAPI app
│   └── requirements.txt
└── frontend/
    ├── app/
    │   └── index.tsx        # Main screen
    ├── app.json
    ├── babel.config.js
    ├── package.json
    └── tsconfig.json
```

---

## How it works

1. User types a prompt in the app
2. Expo sends `POST /generate` to FastAPI
3. FastAPI calls HuggingFace Inference API (Wan 2.1 1.3B)
4. The returned video bytes are saved and served back
5. Expo plays the video inline

> Generation takes **1–3 minutes** on the free HuggingFace tier.

# API Setup Guide

## Google Cloud Setup

### 1. Create Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project
3. Enable the following APIs:
   - **Speech-to-Text API**
   - **Text-to-Speech API**
   - **Cloud Translation API** (optional, for fallback)

### 2. Create Service Account for Speech & TTS

```bash
# Set your project ID
export PROJECT_ID="your-project-id"

# Create service account
gcloud iam service-accounts create healthcare-translation \
    --display-name="Healthcare Translation App"

# Grant necessary roles
gcloud projects add-iam-policy-binding $PROJECT_ID \
    --member="serviceAccount:healthcare-translation@$PROJECT_ID.iam.gserviceaccount.com" \
    --role="roles/speech.admin"

gcloud projects add-iam-policy-binding $PROJECT_ID \
    --member="serviceAccount:healthcare-translation@$PROJECT_ID.iam.gserviceaccount.com" \
    --role="roles/texttospeech.admin"

# Create and download key
gcloud iam service-accounts keys create credentials.json \
    --iam-account="healthcare-translation@$PROJECT_ID.iam.gserviceaccount.com"
```

### 3. Set Environment Variable

```bash
export GOOGLE_APPLICATION_CREDENTIALS="$(pwd)/credentials.json"
```

## Gemini API Setup

### 1. Get Gemini API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Click "Create API key"
3. Copy the key

### 2. Add to Environment

```bash
export GEMINI_API_KEY="your-api-key-here"
```

### 3. Save to .env File

```bash
cp .env.example .env

# Edit .env with your values
cat .env
# GOOGLE_APPLICATION_CREDENTIALS=path/to/credentials.json
# GEMINI_API_KEY=your_key_here
```

## Local Development Setup

```bash
# 1. Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set up credentials
export GOOGLE_APPLICATION_CREDENTIALS="./credentials.json"
export GEMINI_API_KEY="your-gemini-key"

# 4. Run app
streamlit run app.py
```

## Streamlit Cloud Deployment

### 1. Push to GitHub

```bash
git add .
git commit -m "Healthcare translation app"
git push origin main
```

### 2. Deploy on Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Click "New app"
3. Select your GitHub repo and `app.py`
4. Set secrets in "Advanced settings":
   - `GEMINI_API_KEY`: Your API key
   - `GOOGLE_APPLICATION_CREDENTIALS`: Content of credentials.json (base64-encoded or as JSON)

### 3. Configure Secrets

Create `.streamlit/secrets.toml`:

```toml
GEMINI_API_KEY = "your-key"
google_service_account = {
  "type": "service_account",
  "project_id": "...",
  # ... rest of service account JSON
}
```

## Testing API Access

### Test Speech-to-Text

```python
from google.cloud import speech_v1

client = speech_v1.SpeechClient()
print("Speech-to-Text API: ✓ Connected")
```

### Test Gemini API

```python
import google.generativeai as genai
import os

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel('gemini-pro')
response = model.generate_content("Test")
print("Gemini API: ✓ Connected")
```

### Test Text-to-Speech

```python
from google.cloud import texttospeech

client = texttospeech.TextToSpeechClient()
print("Text-to-Speech API: ✓ Connected")
```

## Quota Limits & Monitoring

### Monitor Usage

```bash
# In Google Cloud Console:
# 1. Go to APIs & Services > Quotas
# 2. Monitor usage for Speech-to-Text, TTS, Generative AI
# 3. Set up alerts for quota limits
```

### Cost Estimation

- **Speech-to-Text**: ~$0.024 per 15 seconds
- **Text-to-Speech**: ~$16 per million characters
- **Gemini API**: Check pricing at ai.google.dev

### Set Spending Limits

```bash
# In Google Cloud Console:
# 1. Billing > Budgets and alerts
# 2. Create budget with alert thresholds
```

## Troubleshooting

### "Permission denied" on credentials

```bash
# Ensure credentials are accessible
chmod 600 credentials.json
export GOOGLE_APPLICATION_CREDENTIALS="$(pwd)/credentials.json"
```

### API quota exceeded

- Add backoff/retry logic
- Implement caching for translations
- Request quota increase in Google Cloud Console

### Service account key compromised

```bash
# Delete and recreate the key immediately
gcloud iam service-accounts keys delete KEY_ID \
    --iam-account=healthcare-translation@$PROJECT_ID.iam.gserviceaccount.com

# Create new key
gcloud iam service-accounts keys create new-credentials.json \
    --iam-account=healthcare-translation@$PROJECT_ID.iam.gserviceaccount.com
```

## Additional Resources

- [Google Cloud Speech-to-Text Documentation](https://cloud.google.com/speech-to-text/docs)
- [Google Cloud Text-to-Speech Documentation](https://cloud.google.com/text-to-speech/docs)
- [Google Generative AI Documentation](https://ai.google.dev/docs)
- [Streamlit Cloud Documentation](https://docs.streamlit.io/streamlit-cloud/get-started)

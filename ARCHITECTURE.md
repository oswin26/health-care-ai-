# Healthcare Translation Web App - Architecture & Development Guide

## System Architecture

### High-Level Design
```
                          HEALTHCARE TRANSLATION WEB APP
                                 Streamlit 1.28.1

┌────────────────────────────────────────────────────────────────────┐
│                         USER INTERFACE LAYER                        │
│                            (app.py - 660 lines)                    │
├────────────────────────────────────────────────────────────────────┤
│  [Recording Interface]  [Transcription UI]  [Translation UI]       │
│  - Duration Slider       - Confidence       - Quality Metrics      │
│  - Recording Modes       - Edit Button      - Edit Button          │
│  - Real-time Status      - Auto-translate   - Language Pair        │
│                                                                     │
│                          Audio Player (gTTS)                       │
└────────────┬────────────────────────────────────────────┬──────────┘
             │                                            │
             ▼                                            ▼
┌─────────────────────────┐            ┌─────────────────────────┐
│  BACKEND PROCESSING     │            │  SECURITY LAYER         │
├─────────────────────────┤            ├─────────────────────────┤
│                         │            │ - Encryption (AES-256)  │
│ 1. Audio Input Layer    │            │ - Session Management    │
│    ├─ sounddevice       │            │ - PHI Detection         │
│    ├─ scipy wavfile     │            │ - Language Validation   │
│    └─ ffmpeg support    │            │ - Rate Limiting         │
│                         │            │ - Audit Logging         │
│ 2. Speech-to-Text       │            │                         │
│    ├─ Whisper base      │            │ Storage: Memory-only    │
│    ├─ Medical terms     │            │ Persistence: 30min      │
│    └─ Quality metrics   │            │ Cleanup: Auto-expire    │
│                         │            └─────────────────────────┘
│ 3. Translation          │
│    ├─ LibreTranslate    │
│    ├─ Medical dict      │
│    └─ Quality scores    │
│                         │
│ 4. Text-to-Speech       │
│    ├─ gTTS (Google)     │
│    ├─ Neural voices     │
│    └─ In-memory audio   │
└─────────────────────────┘

External APIs (Free Tier):
├─ LibreTranslate (Translation) - No API key required
├─ Google Text-to-Speech (Audio) - Free tier
└─ OpenAI Whisper (STT) - Local model, offline
```

### Module Dependencies Graph
```
app.py (Main)
├── modules/__init__.py
│   ├── modules/speech_to_text_free.py
│   │   ├── openai-whisper
│   │   ├── torch
│   │   └── scipy
│   ├── modules/translation_free.py
│   │   ├── translate (LibreTranslate)
│   │   └── json (medical dictionary)
│   └── modules/text_to_speech_free.py
│       ├── gtts
│       ├── io (BytesIO)
│       └── pydub (optional)
├── utils/security.py
│   ├── cryptography
│   ├── uuid
│   ├── datetime
│   └── re (regex)
└── streamlit
    ├── st.session_state
    ├── st.sidebar
    └── st.audio (player)
```

---

## File Structure

```
healthcare-translation-app/
├── app.py                                    # Main Streamlit application (660 lines)
├── requirements.txt                         # All dependencies
├── .streamlit/
│   └── config.toml                         # Streamlit configuration
├── .env.example                            # Environment template
│── modules/                                # Backend module package
│   ├── __init__.py                         # Package initialization (CRITICAL)
│   ├── speech_to_text_free.py              # Whisper integration (175 lines)
│   ├── translation_free.py                 # LibreTranslate integration (166 lines)
│   └── text_to_speech_free.py              # gTTS integration (104 lines)
├── utils/                                  # Utility functions
│   └── security.py                         # Encryption, session, PHI handling
├── docs/                                   # Documentation
│   ├── USER_GUIDE.md                       # User guide (this file)
│   ├── CODE_DOCUMENTATION.md               # Code documentation
│   ├── ARCHITECTURE.md                     # Architecture details
│   └── DEVELOPMENT.md                      # Development workflow
├── tests/                                  # Unit tests (optional)
│   └── test_modules.py
└── README.md                               # Project README
```

---

## Development Workflow

### Environment Setup

**1. Clone Repository**
```bash
git clone <repository-url>
cd healthcare-translation-app
```

**2. Create Virtual Environment**
```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

**3. Install Dependencies**
```bash
pip install -r requirements.txt
```

**First-time Setup Notes:**
- Whisper model (~500MB) downloads on first use
- Takes 2-3 minutes for initial model loading
- Requires 2GB RAM free during download
- Cache location: `~/.cache/whisper/`

**4. Verify Installation**
```bash
python -c "from modules import SpeechToTextProcessor, HealthcareTranslator, TextToSpeechGenerator; print('All modules loaded successfully')"
```

### Running Locally

**Development Mode:**
```bash
streamlit run app.py --logger.level=debug
```
- More verbose logging
- Auto-reload on file changes
- http://localhost:8501

**Production Mode:**
```bash
streamlit run app.py --logger.level=warning --client.showErrorDetails=false
```
- Minimal logging
- Cleaner error messages
- Better performance

**Custom Port:**
```bash
streamlit run app.py --server.port 8502
```

### Development Best Practices

#### 1. Code Style
```python
# Follow PEP 8
# - 4-space indentation
# - Maximum 79-character line length
# - Meaningful variable names

def transcribe_audio(audio_data: np.ndarray, language: str = "English") -> dict:
    """
    Docstring: Brief description.
    
    Args:
        audio_data: NumPy array of audio samples
        language: Language name (e.g., "English")
    
    Returns:
        dict: Results with transcript, confidence, etc.
    """
```

#### 2. Error Handling
```python
# Always wrap external API calls
try:
    result = model.transcribe(audio)
except Exception as e:
    logger.error(f"Transcription failed: {e}")
    return {
        "success": False,
        "error": str(e),
        "transcript": ""
    }
```

#### 3. Session State Management
```python
# Initialize in app.py
if "session" not in st.session_state:
    st.session_state.session = SessionManager.create_session()

# Check expiry before use
if SessionManager.is_expired(st.session_state.session):
    st.warning("Session expired. Refresh page.")
    st.session_state.clear()
```

#### 4. Logging
```python
import logging

logger = logging.getLogger(__name__)
logger.info("Starting transcription")
logger.error(f"Error: {e}")
logger.debug(f"Processing audio: {len(audio)} samples")
```

---

## Adding Features

### Adding a New Language

**Step 1: Update Security Module** (`utils/security.py`)
```python
SUPPORTED_LANGUAGES = {
    # ... existing languages
    "nl": "Dutch",           # RFC 5646 code: language code
    "nl-NL": "Dutch (Netherlands)"  # Optional: region variant
}
```

**Step 2: Update Text-to-Speech** (`modules/text_to_speech_free.py`)
```python
self.voice_configs = {
    # ... existing
    "Dutch": {"lang": "nl", "tld": "nl"}
}
```

**Step 3: Update Speech-to-Text** (Optional enhancement)
```python
self.language_codes = {
    # ... existing
    "Dutch": "nl"
}
```

**Step 4: Test the Language**
```python
# In test script or Streamlit app:
translator = HealthcareTranslator()
result = translator.translate(
    "Patient has hypertension",
    "English", "Dutch",
    "en", "nl"
)
print(result["translation"])  # Should be in Dutch
```

### Adding Medical Terminology

**Step 1: Update Speech-to-Text** (`modules/speech_to_text_free.py`)
```python
self.medical_phrases = [
    # ... existing 20+ terms
    "atrial fibrillation",
    "pulmonary embolism",
    "thrombophlebitis"
]
```

**Step 2: Update Translation** (`modules/translation_free.py`)
```python
self.medical_dictionary = {
    # ... existing
    "atrial fibrillation": {
        "es": "fibrilación auricular",
        "fr": "fibrillation auriculaire",
        "de": "Vorhofflimmern",
        "pt": "fibrilação atrial",
        "ja": "心房細動"
    }
}
```

**Step 3: Test Medical Term Preservation**
```python
text = "Patient presents with atrial fibrillation"
result = processor.transcribe_audio(audio)  # Detects term
result = translator.translate(text, "English", "Spanish", "en", "es")
assert "fibrilación auricular" in result["translation"].lower()
```

### Modifying Audio Recording

**Current Recording Modes:**
```python
# Located in app.py, lines 318-440

if mode == "Fixed duration":
    # Record exact seconds with countdown
    
elif mode == "Voice-activated":
    # Auto-stop after 2 seconds of silence
    
elif mode == "Manual stop":
    # User-controlled stop button
```

**To Add New Mode:**
```python
elif mode == "Custom Logic":
    # Your implementation here
    # Must return: audio_data (NumPy array), sample_rate (int)
    pass
```

**Key Variables:**
```python
duration = st.slider("Recording Duration (seconds)", 5, 60, 15)
sample_rate = 44100  # Must match microphone
threshold_db = -30   # Silence threshold for voice-activated mode
```

### Enhancing Quality Metrics

**Current Quality Scoring:**
```python
# Speech-to-Text: Base confidence + medical term boost
# Translation: 0.98 (medical terms) or 0.85 (general)
# Text-to-Speech: No scoring (audio quality assumed good)
```

**To Add Audio Quality Metrics:**
```python
# In speech_to_text_free.py
import librosa

def analyze_audio_quality(audio_data, sample_rate):
    """Analyze audio signal quality."""
    # Loudness calculation
    loudness = librosa.feature.melspectrogram(y=audio_data, sr=sample_rate)
    
    # Signal-to-noise ratio estimate
    # Clipping detection
    # Return quality metrics
```

---

## Testing Approach

### Unit Testing

**Test Speech-to-Text Module:**
```python
from modules.speech_to_text_free import SpeechToTextProcessor
import numpy as np

processor = SpeechToTextProcessor()

# Generate test audio (1 second silence)
test_audio = np.zeros((16000,), dtype=np.float32)
result = processor.transcribe_audio(test_audio)

assert result["success"] == True
assert "transcript" in result
assert "confidence" in result
assert "medical_terms_detected" in result
```

**Test Translation Module:**
```python
from modules.translation_free import HealthcareTranslator

translator = HealthcareTranslator()

# Test medical term preservation
text = "acute myocardial infarction"
result = translator.translate(text, "English", "Spanish", "en", "es")

assert result["success"] == True
assert result["quality_score"] >= 0.98  # Medical terms detected
assert "infarto" in result["translation"].lower()
```

**Test Text-to-Speech Module:**
```python
from modules.text_to_speech_free import TextToSpeechGenerator
import io

tts = TextToSpeechGenerator()

# Test audio generation
audio_data = tts.generate_speech(
    "Hello world",
    "English"
)

assert audio_data is not None
assert len(audio_data) > 0
assert isinstance(audio_data, bytes)
```

### Integration Testing

**Complete Workflow Test:**
```bash
# 1. Record 10-second audio
# 2. Transcribe with confidence check
# 3. Translate to 3 languages
# 4. Generate speech for each
# 5. Verify quality metrics
# 6. Test manual editing
# 7. Verify session management
```

### Performance Testing

```bash
# Measure processing times
# Monitor memory usage
# Check for memory leaks on long runs
# Test with large audio files
# Stress test with rapid requests
```

---

## Debugging Guide

### Common Issues

**Issue 1: Import Error - `ModuleNotFoundError`**
```
Error: No module named 'whisper'
Solution: pip install openai-whisper
```

**Issue 2: Transcription Fails - `[WinError 2]`**
```
Error: The system cannot find the file specified
Root Cause: ffmpeg not in PATH
Solution: 
  1. pip install imageio-ffmpeg
  2. Copy ffmpeg.exe to venv/Scripts
  3. Verify: where ffmpeg
```

**Issue 3: Session Expires - `KeyError: 'session'`**
```
Error: Session key missing from state
Solution: 
  - Re-run the app
  - Check SessionManager.is_expired()
  - Clear browser cache
```

**Issue 4: Audio Won't Record - Permission Denied**
```
Error: PermissionError on microphone access
Solution:
  - Check OS microphone permissions
  - Run app with admin privileges
  - Test microphone with system audio
```

### Debug Logging

**Enable Debug Mode:**
```bash
streamlit run app.py --logger.level=debug
```

**Add Debug Prints:**
```python
import logging

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

logger.debug(f"Audio shape: {audio_data.shape}")
logger.debug(f"Confidence: {result['confidence']}")
```

### Profiling Performance

```python
import time
import cProfile

start = time.time()
result = processor.transcribe_audio(audio_data)
end = time.time()
print(f"Transcription took {end - start:.2f}s")

# For detailed profiling:
cProfile.run("processor.transcribe_audio(audio_data)")
```

---

## Security Considerations

### HIPAA Compliance

**Currently Compliant:**
- ✅ No permanent storage
- ✅ Memory-only processing
- ✅ Session auto-expiry (30 min)
- ✅ PHI detection available
- ✅ Data encryption supported

**For Full HIPAA Compliance:**
- ❌ Need HIPAA Business Associate Agreement (BAA)
- ❌ Audit logging required
- ❌ Access controls needed
- ❌ Data breach notification plan
- ❌ Encryption at-rest required (use optional encryption)

**Implementation Steps:**
```python
# 1. Enable encryption for all sessions
if st.session_state.session["encryption_enabled"]:
    data = EncryptionManager.encrypt_data(
        data, 
        session_id
    )

# 2. Detect PHI automatically
phi_detected = PHISanitizer.detect_phi(transcript)
if phi_detected:
    st.warning(f"PHI detected: {phi_detected}")

# 3. Log all access
audit_log.append({
    "timestamp": datetime.now(),
    "user": session_id,
    "action": "transcription",
    "status": "success"
})
```

### Data Security Best Practices

**1. Never Log Sensitive Data**
```python
# ❌ WRONG:
logger.info(f"Transcript: {transcript}")

# ✅ RIGHT:
logger.info(f"Transcription completed successfully")
```

**2. Clear Sensitive Data**
```python
# ✅ DO:
if session_expired:
    st.session_state.transcript = None
    st.session_state.translation = None
    del st.session_state.session

# ❌ DON'T:
# Leave data in session state
```

**3. Validate All Input**
```python
# ✅ DO:
if not LanguageValidator.validate_language(lang_code):
    raise ValueError(f"Invalid language: {lang_code}")

# ❌ DON'T:
# Use user input directly without validation
```

---

## Deployment Checklist

### Pre-Deployment

- [ ] All tests passing
- [ ] No hardcoded secrets or API keys
- [ ] Error handling implemented for all API calls
- [ ] Logging configured appropriately
- [ ] HTTPS enabled (if using cloud deployment)
- [ ] Session timeout configured
- [ ] Rate limiting in place
- [ ] Security headers set

### Local Deployment

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Configure environment
cp .env.example .env
# Edit .env with any needed configuration

# 3. Run app
streamlit run app.py --logger.level=warning

# 4. Verify functionality
# Test all major features
# Check performance
# Monitor resource usage
```

### Cloud Deployment (Streamlit Cloud)

```bash
# 1. Create requirements.txt
pip freeze > requirements.txt

# 2. Push to GitHub
git add .
git commit -m "Ready for deployment"
git push

# 3. Go to share.streamlit.io
# Connect GitHub repository
# Deploy!

# 4. Configure secrets (if needed)
# In Streamlit Cloud settings, add any API keys
```

### Docker Deployment

```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["streamlit", "run", "app.py", "--server.port=8501"]
```

```bash
# Build image
docker build -t healthcare-translator .

# Run container
docker run -p 8501:8501 healthcare-translator
```

---

## Performance Optimization

### Current Performance
```
Speech-to-Text: ~1 second per 1 second of audio (CPU)
                ~0.2 seconds per 1 second (with GPU)
Translation:    ~2 seconds per 100 words
Text-to-Speech: ~1 second per 100 words
```

### Optimization Strategies

**1. Use GPU Acceleration**
```python
# In speech_to_text_free.py
if torch.cuda.is_available():
    device = "cuda"
    # 5-10x faster transcription
```

**2. Cache Models**
```python
# Models loaded once at startup
# Not reloaded for each request
@st.cache_resource
def load_whisper_model():
    return whisper.load_model("base")
```

**3. Reduce Model Size**
```python
# Use smaller Whisper model
model = whisper.load_model("tiny")  # 39MB, faster
# vs
model = whisper.load_model("base")  # 140MB, more accurate
```

**4. Parallel Processing**
```python
# For batch processing multiple files
from concurrent.futures import ThreadPoolExecutor

with ThreadPoolExecutor(max_workers=4) as executor:
    futures = [
        executor.submit(transcribe, audio)
        for audio in audio_list
    ]
```

---

## Contributing Guidelines

### Code Review Checklist
- [ ] Code follows PEP 8 style
- [ ] All functions have docstrings
- [ ] Error handling implemented
- [ ] Tests written and passing
- [ ] No security vulnerabilities
- [ ] Performance acceptable
- [ ] Documentation updated

### Pull Request Process
1. Create feature branch: `git checkout -b feature/your-feature`
2. Make changes and commit: `git commit -m "Description"`
3. Push branch: `git push origin feature/your-feature`
4. Create pull request on GitHub
5. Address review feedback
6. Merge when approved

---

## Maintenance & Support

### Regular Maintenance
- Update dependencies monthly: `pip install --upgrade -r requirements.txt`
- Monitor Whisper model updates
- Check for security patches
- Review error logs weekly
- Performance monitoring

### Long-term Support
- Bug fixes within 48 hours
- Security patches within 24 hours
- Feature requests reviewed monthly
- Documentation kept current
- Community support channels

---

**Last Updated:** November 23, 2025
**Version:** 1.0.0
**Maintainer:** Healthcare Translation Team

---

## Quick Reference

### Development Commands
```bash
# Setup
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt

# Run
streamlit run app.py

# Test
pytest tests/

# Deploy
git push origin main

# Debug
streamlit run app.py --logger.level=debug
```

### Key Files to Modify
- **UI Changes:** `app.py` (lines 1-660)
- **STT Logic:** `modules/speech_to_text_free.py`
- **Translation Logic:** `modules/translation_free.py`
- **TTS Logic:** `modules/text_to_speech_free.py`
- **Security:** `utils/security.py`

### Important Endpoints (Local)
- App UI: `http://localhost:8501`
- Health check: App loads without errors
- Session test: Open in incognito window (new session)

### Useful Resources
- [Streamlit Docs](https://docs.streamlit.io)
- [Whisper GitHub](https://github.com/openai/whisper)
- [LibreTranslate Docs](https://github.com/LibreTranslate/LibreTranslate)
- [gTTS GitHub](https://github.com/pndurette/gTTS)

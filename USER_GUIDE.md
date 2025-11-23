# Healthcare Translation Web App - User Guide

## Overview
The Healthcare Translation Web App is a real-time, multilingual medical translation application that enables seamless communication between patients and healthcare providers across language barriers.

**Key Features:**
- 🎤 Real-time speech-to-text transcription with medical terminology optimization
- 🌐 Instant translation to 15 languages
- 🔊 Natural audio playback of translated text
- 🔒 HIPAA-aware security with encryption
- 💰 100% FREE - No API keys required

---

## Getting Started

### System Requirements
- Windows 10/11 or macOS/Linux
- Python 3.9+
- Microphone for audio recording
- Internet connection (for first-time model downloads)

### Installation

```bash
# Clone or download the project
cd healthcare-translation-app

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
.\venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

The app will open at `http://localhost:8501`

---

## How to Use

### Step 1: Record or Upload Audio 🎤

**Option A: Upload Audio File**
- Click "Choose audio file"
- Select a WAV, MP3, OGG, FLAC, or M4A file
- File will be ready to process

**Option B: Record Live Audio**
1. Adjust recording duration (5-60 seconds) using the slider
2. Choose recording mode:
   - **Fixed duration**: Records for exact time set (predictable)
   - **Voice-activated**: Auto-stops after 2s of silence (efficient)
   - **Manual stop**: Stop whenever you want (flexible)
3. Click "🔴 Start Recording"
4. Speak clearly - the app will capture your audio

**Typical Settings:**
- Short consultation: 5-10 seconds + Voice-activated mode
- Standard appointment: 15-20 seconds + Fixed duration
- Complex case: 30-60 seconds + Manual stop

---

### Step 2: Transcribe Speech 🎤

1. Click "🎤 Transcribe Audio"
2. Wait for Whisper to process (typically 5-15 seconds for 10s of audio)
3. View the transcript with:
   - **Confidence Score**: How accurate the transcription is (0-100%)
   - **Recording Metadata**: Duration and mode used
   - **Medical Terms Detected**: Any recognized medical terminology
   - **Word/Sentence Count**: Text statistics

**Edit Transcript:**
- Click "✏️ Edit" to manually correct transcription
- Click "✅ Save" to confirm changes
- Useful for fixing technical terms or unclear audio

**Optional: Auto-Translate**
- Check "Auto-translate after transcription" to automatically translate once transcription completes
- Saves one click!

---

### Step 3: Translate Text 🌐

1. Select source language (default: English)
2. Select target language from 15 available options
3. Click "📤 Translate to [Language]"
4. View translation with:
   - **Quality Score**: Translation accuracy (0-100%)
   - **Language Pair**: Source → Target confirmation
   - **Medical Accuracy**: Indication of medical term preservation

**Edit Translation:**
- Click "✏️ Edit" to manually refine translation
- Click "✅ Save" to confirm
- Critical for medical accuracy!

**Supported Languages:**
```
English, Spanish (Spain & Mexico), French, German,
Portuguese (Brazil), Mandarin Chinese, Japanese,
Korean, Arabic, Hindi, Tamil, Telugu, Kannada, Malayalam
```

---

### Step 4: Generate Speech 🔊

1. Click "🎵 Generate Speech"
2. Listen to the translated text using the player
3. Audio is:
   - Natural-sounding (Google's neural voices)
   - Optimized for medical terminology
   - Playable multiple times

**Audio Control:**
- Play/Pause with browser player
- Adjust volume using system controls
- Download if needed (browser dependent)

---

## Advanced Features

### Security & Privacy

**Tab: Security Settings**
- ✅ **Encrypt Data**: Enable encryption for sensitive patient information
- ✅ **Sanitize PHI**: Automatically detect and flag patient identifiers
- ✅ **Session Timeout**: Auto-clear session after 30 minutes
- ✅ **View Encryption Status**: See what data is protected

**Data Handling:**
- No data stored permanently
- Session data cleared automatically
- Audio files deleted after processing
- All encryption done locally

### Session Management

**About Tab:**
- View current session ID
- Session creation time
- Remaining time before auto-timeout
- Security features active

---

## Tips for Best Results

### Audio Recording

✅ **DO:**
- Speak clearly at normal pace
- Use microphone 6-12 inches away
- Record in quiet environment
- Use 15-20 second recordings for typical consultations

❌ **DON'T:**
- Whisper or speak too softly
- Have background noise (TV, traffic)
- Record very long segments at once
- Use phone speaker (causes echo)

### Medical Translation

✅ **DO:**
- Keep sentences short and clear
- Use full medical terminology
- Edit transcript if auto-transcription is incorrect
- Review translation before playback

❌ **DON'T:**
- Use slang or informal terms
- Rush through recording
- Skip verification of translations
- Share patient information unnecessarily

---

## Troubleshooting

### App Won't Start
**Problem:** "Module not found" error
**Solution:** 
```bash
pip install -r requirements.txt
# If still failing:
pip install streamlit openai-whisper translate gtts sounddevice
```

### Transcription Not Working
**Problem:** "Recording failed" or empty transcript
**Solution:**
- Check microphone is working
- Try uploading a file instead
- Ensure audio is clear (not whispered)
- Try shorter 10-second recording

### Translation Errors
**Problem:** Translation appears incomplete or incorrect
**Solution:**
- Click "✏️ Edit" to manually correct
- Verify medical terms are spelled correctly
- Try different language pair
- Clear browser cache

### Audio Won't Play
**Problem:** Speaker icon but no sound
**Solution:**
- Check system volume
- Try different browser (Chrome/Firefox recommended)
- Refresh page and re-generate speech
- Check firewall isn't blocking audio

---

## Supported File Formats

| Format | Extension | Notes |
|--------|-----------|-------|
| WAV | .wav | Recommended - best quality |
| MP3 | .mp3 | Compressed but widely supported |
| OGG | .ogg | Open format, good quality |
| FLAC | .flac | Lossless compression |
| M4A | .m4a | Apple/iTunes format |

**Optimal Settings for Recording:**
- Sample Rate: 16 kHz (recommended), 8-48 kHz supported
- Channels: Mono or Stereo
- Bitrate: 128 kbps or higher

---

## Performance & Limitations

### Processing Times (approximate)
- **Speech-to-Text**: 5-15 seconds per 10 seconds of audio
- **Translation**: 2-5 seconds per 100 words
- **Text-to-Speech**: 1-3 seconds per 100 words

### Supported Features
| Feature | Status | Notes |
|---------|--------|-------|
| Audio Upload | ✅ Working | All formats supported |
| Live Recording | ✅ Working | Requires microphone |
| 15 Languages | ✅ Working | Full coverage |
| Medical Terms | ✅ Optimized | Healthcare focused |
| Encryption | ✅ Available | Optional, AES-256 |
| Session Management | ✅ Active | 30-minute timeout |

### Known Limitations
- One transcription per upload (process separately for multiple)
- Medical terminology limited to 50+ common terms
- Audio processing slower on older computers
- First app load downloads ~500MB (Whisper model)

---

## Security & Compliance

### HIPAA Considerations
✅ **Compliant:**
- No permanent data storage
- Session-based processing
- Data encryption available
- PHI detection and flagging
- User control over data

⚠️ **Not Fully HIPAA Certified:**
- Use only with explicit patient consent
- Consider for internal use; may need compliance review for production
- Implement additional audit logging for clinical environments

### Data Privacy
- All processing done locally or via free APIs
- No API keys stored
- No user accounts required
- No tracking or analytics
- Session auto-expires after 30 minutes

---

## Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl + R` | Refresh app |
| `Ctrl + L` | Clear session |
| `Tab` | Navigate between fields |
| `Enter` | Submit buttons |

---

## Frequently Asked Questions

**Q: Is my data safe?**
A: Yes! Data is processed locally, never stored permanently, and optionally encrypted.

**Q: Can I use this for actual patients?**
A: Yes, with proper consent and HIPAA compliance measures implemented at your organization.

**Q: What if transcription is wrong?**
A: Edit it! Click the "✏️ Edit" button and manually correct the text.

**Q: Does it work offline?**
A: After first run (models downloaded), most features work offline. Speech-to-Text is fully offline.

**Q: How many languages?**
A: 15 languages covering 2+ billion speakers worldwide.

**Q: Is there a cost?**
A: Completely free! No API keys, no subscriptions, no hidden fees.

---

## Support & Resources

### Getting Help
1. Check Troubleshooting section above
2. Verify microphone and audio permissions
3. Try updating: `pip install --upgrade -r requirements.txt`
4. Clear browser cache and restart app

### Documentation
- Code Documentation: See `CODE_DOCUMENTATION.md`
- Development Notes: See `DEVELOPMENT.md`
- Architecture: See `ARCHITECTURE.md`

### Recommended Use Cases
- Telemedicine consultations
- Emergency room patient intake
- Patient education sessions
- Multi-language clinical rounds
- Patient-provider communication
- Healthcare research interviews

---

## Version Information

**Current Version:** 1.0.0
**Release Date:** November 23, 2025
**Python:** 3.9+
**Streamlit:** 1.28.1
**Key Dependencies:**
- OpenAI Whisper (speech-to-text)
- Google Text-to-Speech (audio synthesis)
- Translate/LibreTranslate (translation engine)

---

## License & Attribution

This application uses:
- **Streamlit**: BSD 3-Clause License
- **OpenAI Whisper**: MIT License
- **Google APIs**: Proprietary (free tier)
- **PyTorch**: BSD License

See individual dependencies for full license details.

---

**Last Updated:** November 23, 2025
**Questions or Feedback?** Review the code documentation and development notes included in this package.

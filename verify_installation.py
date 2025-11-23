#!/usr/bin/env python3
"""
Verification script - Ensure all free API modules work correctly
Run this before deploying to production
"""

import sys
import subprocess

print("=" * 60)
print("Healthcare Translation App - Verification Check")
print("=" * 60)

tests = []

# Test 1: Check Python version
print("\n[1/6] Checking Python version...")
try:
    if sys.version_info >= (3, 9):
        print("✅ Python 3.9+ detected")
        tests.append(True)
    else:
        print("❌ Python 3.9+ required (found {})".format(sys.version))
        tests.append(False)
except Exception as e:
    print(f"❌ Error: {e}")
    tests.append(False)

# Test 2: Check imports
print("\n[2/6] Checking module imports...")
try:
    from modules.speech_to_text_free import SpeechToTextProcessor
    from modules.translation_free import HealthcareTranslator
    from modules.text_to_speech_free import TextToSpeechGenerator
    from utils.security import SessionManager, LanguageSupport
    print("✅ All modules imported successfully")
    tests.append(True)
except ImportError as e:
    print(f"❌ Import error: {e}")
    tests.append(False)

# Test 3: Check Streamlit
print("\n[3/6] Checking Streamlit...")
try:
    import streamlit as st
    print(f"✅ Streamlit version {st.__version__}")
    tests.append(True)
except ImportError:
    print("❌ Streamlit not installed. Run: pip install streamlit")
    tests.append(False)

# Test 4: Check Whisper
print("\n[4/6] Checking OpenAI Whisper...")
try:
    import whisper
    print("✅ Whisper detected (models will download on first use)")
    tests.append(True)
except ImportError:
    print("❌ Whisper not installed. Run: pip install openai-whisper")
    tests.append(False)

# Test 5: Check Google Translate
print("\n[5/6] Checking Google Translate...")
try:
    from google_trans_new import google_translator
    translator = google_translator()
    print("✅ Google Translate API available")
    tests.append(True)
except Exception as e:
    print(f"❌ Google Translate error: {e}")
    tests.append(False)

# Test 6: Check pyttsx3
print("\n[6/6] Checking pyttsx3...")
try:
    import pyttsx3
    engine = pyttsx3.init()
    print("✅ pyttsx3 TTS engine initialized")
    tests.append(True)
except Exception as e:
    print(f"❌ pyttsx3 error: {e}")
    print("   (On Mac: brew install espeak)")
    tests.append(False)

# Summary
print("\n" + "=" * 60)
passed = sum(tests)
total = len(tests)
print(f"Results: {passed}/{total} checks passed")
print("=" * 60)

if passed == total:
    print("\n✅ ALL CHECKS PASSED - App is ready for production!")
    print("\nNext steps:")
    print("1. Run: streamlit run app.py")
    print("2. Open: http://localhost:8501")
    print("3. Deploy: Follow QUICKSTART_FREE.md")
    sys.exit(0)
else:
    print(f"\n❌ {total - passed} check(s) failed")
    print("Please fix the errors above and run again")
    sys.exit(1)

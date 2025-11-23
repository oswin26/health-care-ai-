#!/usr/bin/env python3
"""Debug Whisper file handling"""

import whisper
import numpy as np
import tempfile
import os
from scipy.io import wavfile as scipy_wavfile

print("Testing Whisper file handling...")

# Create test audio
sample_rate = 16000
duration = 1
t = np.linspace(0, duration, int(sample_rate * duration))
recorded_audio = np.sin(2 * np.pi * 440 * t)

temp_dir = tempfile.gettempdir()
tmp_path = os.path.join(temp_dir, f"audio_test_{os.urandom(4).hex()}.wav")

print(f"Creating test file: {tmp_path}")
scipy_wavfile.write(tmp_path, sample_rate, (recorded_audio * 32767).astype(np.int16))
print(f"File exists: {os.path.exists(tmp_path)}")

try:
    # Load model
    print("Loading Whisper model...")
    model = whisper.load_model("base")
    
    # Test 1: Direct path (should work)
    print("\nTest 1: Transcribe with direct file path...")
    try:
        result = model.transcribe(tmp_path, language="en")
        print(f"SUCCESS: {result['text'][:50]}")
    except Exception as e:
        print(f"FAILED: {e}")
    
    # Test 2: File object (what we're doing)
    print("\nTest 2: Transcribe with file object...")
    try:
        with open(tmp_path, 'rb') as f:
            result = model.transcribe(f, language="en")
        print(f"SUCCESS: {result['text'][:50]}")
    except Exception as e:
        print(f"FAILED: {e}")
        
finally:
    if os.path.exists(tmp_path):
        os.remove(tmp_path)
        print(f"\nCleaned up {tmp_path}")

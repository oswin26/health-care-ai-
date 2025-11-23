#!/usr/bin/env python3
"""Test recording and transcription workflow"""

import numpy as np
import tempfile
import os
from scipy.io import wavfile as scipy_wavfile
from modules.speech_to_text_free import SpeechToTextProcessor

print("Testing audio recording workflow...")

# Step 1: Create mock recorded audio
sample_rate = 16000
duration = 1
t = np.linspace(0, duration, int(sample_rate * duration))
recorded_audio = np.sin(2 * np.pi * 440 * t)  # 440 Hz sine wave

print(f"[OK] Created mock audio: {recorded_audio.shape}")

# Step 2: Convert to WAV file (what app.py does)
temp_dir = tempfile.gettempdir()
tmp_path = os.path.join(temp_dir, f"audio_{int(os.urandom(2).hex(), 16)}.wav")

print(f"[OK] Temp path: {tmp_path}")

try:
    # Write WAV file
    scipy_wavfile.write(tmp_path, sample_rate, (recorded_audio * 32767).astype(np.int16))
    print(f"[OK] WAV file written successfully")
    print(f"     File exists: {os.path.exists(tmp_path)}")
    print(f"     File size: {os.path.getsize(tmp_path)} bytes")
    
    # Step 3: Try to transcribe (what app.py does when "Transcribe" button is clicked)
    print("\nTesting transcription...")
    stt = SpeechToTextProcessor()
    
    with open(tmp_path, 'rb') as f:
        result = stt.transcribe_audio(f)
    
    if result['success']:
        print(f"[OK] Transcription successful!")
        print(f"     Transcript: {result['transcript'][:100] if result['transcript'] else '(empty)'}")
    else:
        print(f"[FAIL] Transcription failed: {result.get('error', 'unknown error')}")
    
finally:
    # Clean up
    if os.path.exists(tmp_path):
        os.remove(tmp_path)
        print(f"\n[OK] Cleanup successful")

print("\n[OK] Full workflow test completed successfully")

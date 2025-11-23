#!/usr/bin/env python3
"""Debug the actual Whisper error"""

import whisper
import numpy as np
import tempfile
import os
from scipy.io import wavfile as scipy_wavfile
import traceback

# Create test audio
sample_rate = 16000
duration = 1
t = np.linspace(0, duration, int(sample_rate * duration))
recorded_audio = np.sin(2 * np.pi * 440 * t)

temp_dir = tempfile.gettempdir()
tmp_path = os.path.join(temp_dir, f"audio_debug_{os.urandom(4).hex()}.wav")

print(f"Creating test file: {tmp_path}")
scipy_wavfile.write(tmp_path, sample_rate, (recorded_audio * 32767).astype(np.int16))
print(f"File exists: {os.path.exists(tmp_path)}")
print(f"File size: {os.path.getsize(tmp_path)}")

try:
    model = whisper.load_model("base")
    print("\nAttempting to transcribe...")
    result = model.transcribe(tmp_path, language="en")
    print(f"Success: {result['text'][:50]}")
except Exception as e:
    print(f"\nFull error traceback:")
    traceback.print_exc()
finally:
    if os.path.exists(tmp_path):
        os.remove(tmp_path)

#!/usr/bin/env python3
"""Test if app can initialize without errors"""

try:
    print('[1/4] Importing STT...')
    from modules.speech_to_text_free import SpeechToTextProcessor
    print('[1/4] STT import OK')
    
    print('[2/4] Importing Translation...')
    from modules.translation_free import HealthcareTranslator
    print('[2/4] Translation import OK')
    
    print('[3/4] Importing TTS...')
    from modules.text_to_speech_free import TextToSpeechGenerator
    print('[3/4] TTS import OK')
    
    print('[4/4] Initializing STT processor (loads Whisper model)...')
    stt = SpeechToTextProcessor()
    print('[4/4] STT processor initialized OK')
    
    print('\n✓ All modules loaded successfully - app should work')
    
except Exception as e:
    import traceback
    print(f'\n✗ ERROR: {e}')
    print('\nFull traceback:')
    traceback.print_exc()

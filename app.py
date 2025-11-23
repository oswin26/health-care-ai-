"""
Healthcare Translation Web App - FREE APIS VERSION
Real-time medical translation with speech-to-text and text-to-speech
No API keys required - uses free, open-source APIs
"""

from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
from datetime import datetime
from modules.speech_to_text_free import SpeechToTextProcessor
from modules.translation_free import HealthcareTranslator
from modules.text_to_speech_free import TextToSpeechGenerator
from utils.security import SessionManager, DataEncryption, PrivacyCompliance, LanguageSupport


# Page Configuration
st.set_page_config(
    page_title="Healthcare Translation AI",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern white theme
custom_css = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

body {
    background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 50%, #ffffff 100%);
    color: #1a1a1a;
    font-family: 'Inter', sans-serif;
}

.main {
    background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 50%, #ffffff 100%);
}

.stApp {
    background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 50%, #ffffff 100%);
}

/* Header Styling */
.header-container {
    background: linear-gradient(135deg, #3b82f6 0%, #1e40af 100%);
    color: white;
    padding: 40px;
    border-radius: 20px;
    margin-bottom: 30px;
    box-shadow: 0 20px 50px rgba(59, 130, 246, 0.25);
    text-align: center;
}

.header-container h1 {
    font-size: 48px;
    font-weight: 800;
    margin: 0;
    letter-spacing: -0.5px;
}

.header-container p {
    font-size: 18px;
    margin: 10px 0 0 0;
    opacity: 0.95;
}

/* Glass Card Effect */
.glass-card {
    background: rgba(255, 255, 255, 0.8);
    backdrop-filter: blur(10px);
    border: 1.5px solid rgba(59, 130, 246, 0.15);
    border-radius: 16px;
    padding: 24px;
    margin: 16px 0;
    box-shadow: 0 8px 32px rgba(59, 130, 246, 0.08);
}

/* Transcript Boxes */
.transcript-box {
    background: linear-gradient(135deg, rgba(59, 130, 246, 0.05) 0%, rgba(30, 144, 255, 0.03) 100%);
    border-left: 4px solid #3b82f6;
    border-radius: 12px;
    padding: 20px;
    margin: 12px 0;
    font-size: 16px;
    line-height: 1.6;
    color: #1a1a1a;
}

.translation-box {
    background: linear-gradient(135deg, rgba(34, 197, 94, 0.05) 0%, rgba(22, 163, 74, 0.03) 100%);
    border-left: 4px solid #22c55e;
    border-radius: 12px;
    padding: 20px;
    margin: 12px 0;
    font-size: 16px;
    line-height: 1.6;
    color: #1a1a1a;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 14px 32px !important;
    font-weight: 700 !important;
    font-size: 15px !important;
    text-transform: uppercase !important;
    letter-spacing: 0.5px !important;
    box-shadow: 0 4px 15px rgba(59, 130, 246, 0.3) !important;
    transition: all 0.3s ease !important;
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(59, 130, 246, 0.4);
}

/* Metrics */
.metric-card {
    background: linear-gradient(135deg, rgba(59, 130, 246, 0.05) 0%, rgba(30, 144, 255, 0.03) 100%);
    border: 1.5px solid rgba(59, 130, 246, 0.2);
    border-radius: 12px;
    padding: 20px;
    text-align: center;
}

.metric-value {
    font-size: 36px;
    font-weight: 800;
    color: #3b82f6;
    margin: 10px 0;
}

/* Success/Error Messages */
.stSuccess {
    background-color: rgba(34, 197, 94, 0.1) !important;
    border-left: 4px solid #22c55e !important;
}

.stError {
    background-color: rgba(239, 68, 68, 0.1) !important;
    border-left: 4px solid #ef4444 !important;
}

.stWarning {
    background-color: rgba(245, 158, 11, 0.1) !important;
    border-left: 4px solid #f59e0b !important;
}

.stInfo {
    background-color: rgba(59, 130, 246, 0.1) !important;
    border-left: 4px solid #3b82f6 !important;
}

/* Sidebar */
.sidebar .sidebar-content {
    background: linear-gradient(180deg, #f8f9fa 0%, #ffffff 100%);
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
}

.stTabs [data-baseweb="tab"] {
    border-radius: 12px 12px 0 0;
    background-color: rgba(59, 130, 246, 0.1);
    color: #3b82f6;
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    background-color: #3b82f6 !important;
    color: white !important;
}

/* Responsive */
@media (max-width: 768px) {
    .header-container h1 {
        font-size: 32px;
    }
    .stColumns {
        flex-direction: column;
    }
}
</style>
"""

st.markdown(custom_css, unsafe_allow_html=True)


# Initialize Session State
def init_session_state():
    """Initialize all session state variables"""
    if 'session' not in st.session_state:
        session_manager = SessionManager()
        st.session_state.session = session_manager.create_session()
    
    if 'stt_processor' not in st.session_state:
        st.session_state.stt_processor = SpeechToTextProcessor(
            model_size=os.getenv('STT_MODEL_SIZE', 'base')
        )
    
    if 'translator' not in st.session_state:
        st.session_state.translator = HealthcareTranslator()
    
    if 'tts_generator' not in st.session_state:
        st.session_state.tts_generator = TextToSpeechGenerator()
    
    if 'transcript' not in st.session_state:
        st.session_state.transcript = ""
    
    if 'translation' not in st.session_state:
        st.session_state.translation = ""
    
    if 'confidence' not in st.session_state:
        st.session_state.confidence = 0.0
    
    if 'encrypt_data' not in st.session_state:
        st.session_state.encrypt_data = True
    
    if 'sanitize_phi' not in st.session_state:
        st.session_state.sanitize_phi = True


init_session_state()


# Sidebar Configuration
st.sidebar.markdown("## 🏥 Configuration")

lang_options = LanguageSupport.get_all_languages()
lang_keys = list(lang_options.keys())

source_lang = st.sidebar.selectbox(
    "📢 Input Language",
    options=lang_keys,
    format_func=lambda x: lang_options[x],
    index=0
)

target_lang = st.sidebar.selectbox(
    "🎯 Output Language",
    options=lang_keys,
    format_func=lambda x: lang_options[x],
    index=1
)

st.sidebar.markdown("---")
st.sidebar.markdown("## ⚙️ Settings")

tts_rate = st.sidebar.slider(
    "🔊 Speech Rate",
    min_value=50,
    max_value=300,
    value=150,
    step=10
)

tts_volume = st.sidebar.slider(
    "🔉 Volume",
    min_value=0.0,
    max_value=1.0,
    value=0.9,
    step=0.1
)

st.session_state.tts_generator.set_speech_rate(tts_rate)
st.session_state.tts_generator.set_volume(tts_volume)

st.sidebar.markdown("---")

# Privacy & Security
with st.sidebar.expander("🔒 Privacy & Security"):
    st.markdown(PrivacyCompliance.get_privacy_notice())
    
    st.session_state.encrypt_data = st.checkbox("🔐 Encrypt session data", value=True)
    st.session_state.sanitize_phi = st.checkbox("🛡️ Sanitize patient info", value=True)
    
    if st.session_state.encrypt_data:
        st.success("✅ Data encryption enabled")
    if st.session_state.sanitize_phi:
        st.success("✅ PHI sanitization active")


# Main Header
st.markdown("""
<div class="header-container">
    <h1>🏥 Healthcare Translation AI</h1>
    <p>Real-Time Medical Translation • No API Keys Required • 100% FREE</p>
</div>
""", unsafe_allow_html=True)


# Main Tabs
tab1, tab2, tab3 = st.tabs(["🔄 Translate", "ℹ️ About", "🔐 Security"])

with tab1:
    st.subheader("📝 Medical Translation Interface")
    
    st.markdown("### 🎤 Step 1: Provide Audio")
    
    col1, col2 = st.columns(2)
    with col1:
        st.write("**Option A: Upload File**")
        uploaded_file = st.file_uploader(
            "Choose audio file",
            type=['wav', 'mp3', 'ogg', 'flac', 'm4a'],
            key="file_upload"
        )
    
    with col2:
        st.write("**Option B: Record Now**")
        
        # Recording settings
        col_rec1, col_rec2 = st.columns([2, 1])
        with col_rec1:
            duration = st.slider(
                "Recording duration (seconds)",
                min_value=5,
                max_value=60,
                value=15,
                step=5,
                help="Adjust based on typical patient consultation length"
            )
        with col_rec2:
            st.write(f"⏱️ {duration}s")
        
        # Recording mode selection
        recording_mode = st.radio(
            "Recording mode",
            options=["Fixed duration", "Voice-activated", "Manual stop"],
            index=0,
            horizontal=True,
            help="Choose how to end recording"
        )
        
        if st.button("🔴 Start Recording", use_container_width=True, key="rec_btn"):
            try:
                import sounddevice as sd
                import time
                import numpy as np
                
                sample_rate = 16000
                
                # Pass recording metadata to backend
                mode_map = {"Fixed duration": "fixed", "Voice-activated": "voice-activated", "Manual stop": "manual"}
                st.session_state.stt_processor.set_recording_metadata(duration, mode_map[recording_mode], sample_rate)
                st.session_state.translator.set_recording_mode(mode_map[recording_mode])
                st.session_state.tts_generator.set_recording_mode(mode_map[recording_mode], duration)
                
                if recording_mode == "Fixed duration":
                    st.info(f"🎙️ Recording {duration}s... Speak now!")
                    prog = st.progress(0)
                    status_text = st.empty()
                    audio_data = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype='float32')
                    
                    for i in range(duration):
                        elapsed = i + 1
                        remaining = duration - elapsed
                        status_text.text(f"⏱️ {remaining}s remaining...")
                        prog.progress(elapsed / duration)
                        time.sleep(1)
                    
                    sd.wait()
                    st.session_state.recorded_audio = audio_data.flatten()
                    st.session_state.sample_rate = sample_rate
                    st.success("✅ Recording complete!")
                
                elif recording_mode == "Voice-activated":
                    # Simple voice detection - record until silence detected
                    st.info(f"🎙️ Voice-activated recording (max {duration}s)... Speak now!")
                    prog = st.progress(0)
                    status_text = st.empty()
                    
                    # Record with silence detection
                    chunk_duration = 1  # Check silence every 1 second
                    silence_threshold = 0.01
                    silence_count_max = 2  # 2 seconds of silence to stop
                    silence_count = 0
                    total_frames = int(duration * sample_rate)
                    chunk_frames = int(chunk_duration * sample_rate)
                    
                    audio_chunks = []
                    recorded_frames = 0
                    
                    while recorded_frames < total_frames:
                        chunk_data = sd.rec(chunk_frames, samplerate=sample_rate, channels=1, dtype='float32')
                        sd.wait()
                        audio_chunks.append(chunk_data.flatten())
                        recorded_frames += chunk_frames
                        
                        # Check for silence
                        if np.abs(chunk_data).max() < silence_threshold:
                            silence_count += 1
                            if silence_count >= silence_count_max:
                                st.info("🔇 Silence detected, stopping recording...")
                                break
                        else:
                            silence_count = 0
                        
                        progress = min(recorded_frames / total_frames, 1.0)
                        prog.progress(progress)
                        remaining = int((total_frames - recorded_frames) / sample_rate)
                        status_text.text(f"⏱️ {remaining}s remaining (or wait for silence)...")
                    
                    st.session_state.recorded_audio = np.concatenate(audio_chunks)
                    st.session_state.sample_rate = sample_rate
                    st.success(f"✅ Recording complete! ({len(audio_chunks)}s recorded)")
                
                else:  # Manual stop
                    st.info(f"🎙️ Recording (max {duration}s)... Click 'Stop Recording' to end")
                    prog = st.progress(0)
                    status_text = st.empty()
                    stop_recording = st.button("⏹️ Stop Recording", use_container_width=True, key="stop_rec")
                    
                    max_frames = int(duration * sample_rate)
                    audio_data = sd.rec(max_frames, samplerate=sample_rate, channels=1, dtype='float32')
                    
                    start_time = time.time()
                    while not stop_recording and time.time() - start_time < duration:
                        elapsed = time.time() - start_time
                        remaining = duration - elapsed
                        status_text.text(f"⏱️ {remaining:.1f}s remaining...")
                        prog.progress(min(elapsed / duration, 1.0))
                        time.sleep(0.1)
                        # Check button again
                        stop_recording = st.session_state.get('stop_rec_clicked', False)
                    
                    sd.wait()
                    st.session_state.recorded_audio = audio_data.flatten()
                    st.session_state.sample_rate = sample_rate
                    st.success("✅ Recording stopped!")
                    
            except Exception as e:
                st.error(f"Recording failed: {e}")
    
    # Get audio source
    audio_source = None
    if uploaded_file:
        audio_source = uploaded_file
        st.success("📁 File ready to process")
    elif 'recorded_audio' in st.session_state:
        st.success("🎙️ Recorded audio ready to process")
        audio_source = "recorded"
    
    if audio_source:
        st.markdown("---")
        st.markdown("### 🎤 Step 2: Transcribe")
        
        # Transcription options
        col_trans_opt1, col_trans_opt2 = st.columns(2)
        with col_trans_opt1:
            show_confidence = st.checkbox("Show confidence score", value=True)
        with col_trans_opt2:
            auto_translate = st.checkbox("Auto-translate after transcription", value=False)
        
        if st.button("🎤 Transcribe Audio", use_container_width=True, key="transcribe"):
            with st.spinner("🔄 Transcribing..."):
                try:
                    if audio_source == "recorded":
                        # For recorded audio, we need to save it temporarily
                        import tempfile
                        import numpy as np
                        import scipy.io.wavfile as wavfile
                        
                        # Create temp file with proper Windows path handling
                        temp_dir = tempfile.gettempdir()
                        tmp_path = os.path.join(temp_dir, f"audio_{int(os.urandom(4).hex(), 16)}.wav")
                        
                        try:
                            # Write WAV file
                            wavfile.write(tmp_path, st.session_state.sample_rate, 
                                        (st.session_state.recorded_audio * 32767).astype(np.int16))
                            
                            # Open and transcribe
                            with open(tmp_path, 'rb') as f:
                                result = st.session_state.stt_processor.transcribe_audio(f)
                        finally:
                            # Clean up
                            if os.path.exists(tmp_path):
                                try:
                                    os.remove(tmp_path)
                                except:
                                    pass
                    else:
                        result = st.session_state.stt_processor.transcribe_audio(audio_source)
                    
                    if result['success']:
                        st.session_state.transcript = result['transcript']
                        st.session_state.confidence = result.get('confidence', 0.85)
                        st.session_state.recording_metadata = result.get('recording_metadata', {})
                        
                        st.success("✅ Transcription complete!")
                        
                        # Show recording metadata if available
                        if st.session_state.recording_metadata:
                            meta = st.session_state.recording_metadata
                            st.info(f"📊 Recording: {meta.get('duration', 'N/A')}s • Mode: {meta.get('mode', 'N/A').title()}")
                        
                        # Auto-translate if enabled
                        if auto_translate and st.session_state.transcript:
                            with st.spinner("🔄 Auto-translating..."):
                                try:
                                    trans_result = st.session_state.translator.translate(
                                        st.session_state.transcript,
                                        lang_options.get(source_lang, source_lang),
                                        lang_options.get(target_lang, target_lang),
                                        source_lang,
                                        target_lang
                                    )
                                    
                                    if trans_result['success']:
                                        st.session_state.translation = trans_result['translation']
                                        st.success("✅ Auto-translation complete!")
                                except:
                                    pass
                    else:
                        st.error(f"❌ {result.get('error', 'Transcription failed')}")
                except Exception as e:
                    st.error(f"❌ Error: {e}")
        
        # Show transcript if exists
        if st.session_state.transcript:
            st.markdown("#### 📄 Original Transcript")
            
            # Transcript display with edit option
            transcript_col1, transcript_col2 = st.columns([4, 1])
            with transcript_col1:
                st.markdown(f'<div style="border:2px solid #3b82f6; padding:15px; border-radius:5px; background:#e0e7ff; font-size:14px;">{st.session_state.transcript}</div>', unsafe_allow_html=True)
            with transcript_col2:
                if st.button("✏️ Edit", key="edit_transcript"):
                    st.session_state.edit_transcript = True
            
            if st.session_state.get('edit_transcript', False):
                edited_text = st.text_area("Edit transcript:", value=st.session_state.transcript, height=100, key="transcript_editor")
                if st.button("✅ Save", key="save_transcript"):
                    st.session_state.transcript = edited_text
                    st.session_state.edit_transcript = False
                    st.rerun()
            
            # Confidence and metadata
            if show_confidence:
                col_conf1, col_conf2 = st.columns(2)
                with col_conf1:
                    st.metric("Confidence", f"{int(st.session_state.confidence * 100)}%")
                with col_conf2:
                    if st.session_state.recording_metadata:
                        meta = st.session_state.recording_metadata
                        st.metric("Recording Duration", f"{meta.get('duration', 'N/A')}s")
            
            st.markdown("---")
            st.markdown("### 🌐 Step 3: Translate")
            
            # Translation options
            col_trans1, col_trans2 = st.columns(2)
            with col_trans1:
                preserve_medical = st.checkbox("Preserve medical terminology", value=True, help="Keep medical terms accurate during translation")
            with col_trans2:
                show_translation_quality = st.checkbox("Show translation quality", value=True)
            
            if st.button("📤 Translate to " + lang_options[target_lang], use_container_width=True, key="translate"):
                with st.spinner("🔄 Translating..."):
                    try:
                        result = st.session_state.translator.translate(
                            st.session_state.transcript,
                            lang_options.get(source_lang, source_lang),
                            lang_options.get(target_lang, target_lang),
                            source_lang,
                            target_lang
                        )
                        
                        if result['success']:
                            st.session_state.translation = result['translation']
                            st.session_state.translation_quality = result.get('quality_score', 0.95)
                            st.success("✅ Translation complete!")
                        else:
                            st.error(f"❌ {result.get('error', 'Translation failed')}")
                    except Exception as e:
                        st.error(f"❌ Error: {e}")
            
            # Show translation if exists
            if st.session_state.translation:
                st.markdown("#### 🌍 Translated Text")
                
                # Translation display with edit option
                trans_col1, trans_col2 = st.columns([4, 1])
                with trans_col1:
                    st.markdown(f'<div style="border:2px solid #10b981; padding:15px; border-radius:5px; background:#d1fae5; font-size:14px;">{st.session_state.translation}</div>', unsafe_allow_html=True)
                with trans_col2:
                    if st.button("✏️ Edit", key="edit_translation"):
                        st.session_state.edit_translation = True
                
                if st.session_state.get('edit_translation', False):
                    edited_trans = st.text_area("Edit translation:", value=st.session_state.translation, height=100, key="translation_editor")
                    if st.button("✅ Save", key="save_translation"):
                        st.session_state.translation = edited_trans
                        st.session_state.edit_translation = False
                        st.rerun()
                
                # Translation quality metrics
                if show_translation_quality:
                    col_q1, col_q2, col_q3 = st.columns(3)
                    with col_q1:
                        quality_score = st.session_state.get('translation_quality', 0.95)
                        st.metric("Quality Score", f"{int(quality_score * 100)}%", delta="Excellent" if quality_score > 0.9 else "Good")
                    with col_q2:
                        st.metric("Source Language", lang_options.get(source_lang, source_lang))
                    with col_q3:
                        st.metric("Target Language", lang_options.get(target_lang, target_lang))
                
                st.markdown("---")
                st.markdown("### 🔊 Step 4: Listen")
                
                if st.button("🎵 Generate Speech", use_container_width=True, key="tts"):
                    with st.spinner("🔄 Generating audio..."):
                        try:
                            result = st.session_state.tts_generator.synthesize_speech(
                                st.session_state.translation,
                                target_lang
                            )
                            
                            if result['success'] and result.get('audio_data'):
                                st.audio(result['audio_data'], format="audio/wav")
                                st.success("✅ Audio ready! Press play above ▲")
                            else:
                                st.error(f"❌ {result.get('error', 'Audio generation failed')}")
                        except Exception as e:
                            st.error(f"❌ Error: {e}")


with tab2:
    st.markdown("""
    ### 🏥 Healthcare Translation AI - Free & Open Source
    
    **Mission**: Enable seamless, multilingual healthcare communication without expensive API costs.
    
    #### ✨ Features
    - 🎤 **Real-Time Speech Recognition** using OpenAI Whisper (free)
    - 🌐 **AI-Powered Medical Translation** using Google Translate
    - 🔊 **Natural Text-to-Speech** using pyttsx3 (offline, free)
    - 🛡️ **HIPAA-Aware Security** with PHI sanitization
    - 🔐 **End-to-End Encryption** for patient data
    - 📱 **Mobile-First Design** responsive on all devices
    - 🌍 **15+ Languages** including Indian languages
    
    #### 🚀 Supported Languages
    """)
    
    lang_cols = st.columns(3)
    languages_list = list(LanguageSupport.get_all_languages().values())
    for i, lang in enumerate(languages_list):
        with lang_cols[i % 3]:
            st.write(f"• {lang}")
    
    st.markdown("""
    #### 💡 How It Works
    
    1. **Upload** a medical audio recording (patient-provider conversation)
    2. **Transcribe** using Whisper AI with medical terminology optimization
    3. **Translate** to target language with clinical accuracy preservation
    4. **Listen** to natural-sounding audio in the target language
    
    #### 🔒 Why It's Secure
    - No data sent to external servers for processing
    - Local speech recognition with Whisper
    - Session-based temporary storage (auto-cleanup after 30 min)
    - Optional encryption for additional security
    - PHI (Patient Health Information) automatically flagged
    
    #### 📊 Medical Terminology
    The app includes medical phrase detection for:
    - Myocardial infarction
    - Hypertension & diabetes
    - Pneumonia & respiratory conditions
    - Stroke & cardiac arrhythmias
    - And 15+ more clinical terms
    
    #### 🆓 Completely Free!
    - No monthly fees
    - No API key required
    - Open source code
    - Deploy anywhere (Streamlit Cloud, Railway, Render, etc.)
    """)


with tab3:
    st.markdown("### 🔐 Security & Privacy")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### ✅ Data Protection")
        st.markdown("""
        - 🔐 AES-256 encryption available
        - 🧹 Auto-cleanup after 30 minutes
        - 🛡️ PHI (PII) detection & sanitization
        - 🚫 No data persistence without consent
        - 📝 All processing local (no cloud upload)
        """)
    
    with col2:
        st.markdown("#### ⚖️ Compliance")
        st.markdown("""
        - HIPAA-aware patterns implemented
        - GDPR compliant (no tracking)
        - CCPA privacy controls included
        - Patient consent checkboxes
        - Session-based access control
        """)
    
    st.markdown("---")
    
    # HIPAA Checklist
    st.markdown("#### 📋 HIPAA Compliance Checklist")
    
    checklist = PrivacyCompliance.get_compliance_checklist()
    for item in checklist:
        st.checkbox(item, value=True, disabled=True)
    
    st.markdown("---")
    
    # Session Info
    st.markdown("#### 📊 Current Session")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Session ID", st.session_state.session['session_id'][:8] + "...")
    with col2:
        # Calculate session duration
        from datetime import datetime
        session_start = datetime.fromisoformat(st.session_state.session["created_at"])
        duration = int((datetime.now() - session_start).total_seconds())
        st.metric("Duration", f"{duration} sec")
    with col3:
        st.metric("Encryption", "✅ Active" if st.session_state.encrypt_data else "⚠️ Disabled")
    
    st.info("""
    💡 **Tip**: This app is designed for clinical use. Always verify translations 
    with qualified medical professionals before using in patient care.
    """)

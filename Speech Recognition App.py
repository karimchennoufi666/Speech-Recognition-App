import streamlit as st
import speech_recognition as sr
import pyaudio
def record_from_mic():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        st.info("Adjusting for ambient noise... stay quiet for a sec.")
        r.adjust_for_ambient_noise(source)  # helps with background noise
        st.info("Listening... start speaking.")
        audio_data = r.listen(source, timeout=5, phrase_time_limit=10)  # listen for up to 10 seconds
        st.info("Recording finished.")
    return audio_data

def transcribe_audio(audio_data, language="en-US"):
    r = sr.Recognizer()
    try:
        text = r.recognize_google(audio_data, language=language)
        return text
    except sr.UnknownValueError:
        return "Sorry, I could not understand audio."
    except sr.RequestError:
        return "Speech recognition service unavailable."

def main():
    st.title("Speech Recognition App (Live Mic)")
    
    language_options = st.selectbox(
        'Choose a language',
        {"English": "en-US", "French": "fr-FR", "Spanish": "es-ES"}
    )
    
    if st.button("Record from Microphone"):
        audio_data = record_from_mic()
        text = transcribe_audio(audio_data, language=language_options)
        st.write("Transcription:", text)
        st.download_button("Download transcription", text)

if __name__ == "__main__":
    main()
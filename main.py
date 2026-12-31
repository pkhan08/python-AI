"""Voice-controlled AI assistant demo.

Set OPENAI_API_KEY in your environment before running. Audio input requires
a working microphone and a compatible PortAudio installation.
"""

import os
import sys
import tempfile

import pyaudiowpatch as pyaudio

# speech_recognition expects the module to be named pyaudio.
sys.modules["pyaudio"] = pyaudio

import speech_recognition as sr
from gtts import gTTS
from openai import OpenAI
from playsound3 import playsound


def build_client() -> OpenAI:
    """Create an OpenAI client using the environment variable."""
    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError(
            "OPENAI_API_KEY is not set. Add your key to the environment first."
        )
    return OpenAI()


def listen(recognizer: sr.Recognizer) -> str | None:
    """Capture one spoken request and convert it to text."""
    with sr.Microphone() as source:
        print("Listening... (say 'exit' to stop)")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = recognizer.listen(source, timeout=8, phrase_time_limit=20)
        except sr.WaitTimeoutError:
            print("No speech detected. Try again.")
            return None

    try:
        text = recognizer.recognize_google(audio, language="en-IN")
        print(f"You: {text}")
        return text
    except sr.UnknownValueError:
        print("I couldn't understand that. Please try again.")
    except sr.RequestError as exc:
        print(f"Speech recognition service error: {exc}")
    return None


def speak(message: str) -> None:
    """Convert the assistant response to speech and play it."""
    audio_file = None
    try:
        with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as handle:
            audio_file = handle.name
        gTTS(text=message, lang="en", slow=False).save(audio_file)
        playsound(audio_file)
    finally:
        if audio_file and os.path.exists(audio_file):
            os.remove(audio_file)


def main() -> None:
    """Run a simple conversational voice assistant."""
    client = build_client()
    recognizer = sr.Recognizer()
    history = [
        {
            "role": "system",
            "content": "You are Cortana, a helpful, friendly voice assistant.",
        }
    ]

    print("Voice assistant ready.")
    while True:
        user_text = listen(recognizer)
        if not user_text:
            continue
        if user_text.strip().lower() in {"exit", "quit", "stop"}:
            print("Goodbye!")
            break

        history.append({"role": "user", "content": user_text})
        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=history,
            )
            answer = response.choices[0].message.content or "I have no response."
            history.append({"role": "assistant", "content": answer})
            print(f"Assistant: {answer}")
            speak(answer)
        except Exception as exc:
            print(f"Assistant request failed: {exc}")
            history.pop()


if __name__ == "__main__":
    main()

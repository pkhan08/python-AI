# Python Voice AI Assistant

A Python voice-assistant demo that listens through a microphone, converts speech to text, sends the text to the OpenAI API, and reads the response aloud.

## How it works

1. **Speech input:** SpeechRecognition captures microphone audio.
2. **Speech-to-text:** Google's speech recognition service transcribes the audio (requires internet access).
3. **AI response:** The OpenAI API generates a conversational response.
4. **Text-to-speech:** gTTS converts the response into an MP3 file.
5. **Audio playback:** playsound3 plays the generated response.

## Requirements

- Python 3.10 or newer.
- A working microphone and audio output.
- Internet access for speech recognition, OpenAI responses and gTTS.
- An OpenAI API key.

## Install

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install openai SpeechRecognition gTTS playsound3 pyaudiowpatch
```

macOS / Linux (audio/PortAudio system packages may also be required):

```bash
source .venv/bin/activate
python -m pip install --upgrade pip
pip install openai SpeechRecognition gTTS playsound3 pyaudiowpatch
```

## Configure the API key

Set the key in your terminal environment. Do not put real credentials in source code or commit them to GitHub.

Windows PowerShell (current terminal only):

```powershell
$env:OPENAI_API_KEY = "your-api-key"
```

macOS / Linux:

```bash
export OPENAI_API_KEY="your-api-key"
```

## Run

```bash
python main.py
```

Speak after the listening prompt. Say `exit`, `quit` or `stop` to close the assistant.

## Notes

- Microphone access and audio playback depend on the operating system and installed audio drivers.
- Speech recognition and gTTS use external services; audio/text may be sent to those services for processing.
- API usage may incur charges according to your OpenAI account and selected model.
- This is a learning/demo project, not a production voice assistant.

## Maintainer

[Parwez Khan](https://github.com/pkhan08)

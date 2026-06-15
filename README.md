# J.A.R.V.I.S. — Personal AI Voice Assistant (v1.0)

A fully local voice assistant inspired by Iron Man's J.A.R.V.I.S.

Current stack:

* Vosk Wake Word Detection
* Faster-Whisper Speech-to-Text
* Ollama + Llama 3.2
* pyttsx3 Text-to-Speech
* Windows App Launcher
* Screenshot & System Actions

No cloud AI APIs required.

---

# Features

## Voice Activation

Say:

```text
Jarvis
```

J.A.R.V.I.S listens for the wake word continuously.

---

## Speech Recognition

Powered by Faster-Whisper.

Example:

```text
Jarvis
Open Spotify
```

---

## Local AI Brain

Uses Ollama running locally.

Current model:

```text
llama3.2
```

No OpenAI.
No Anthropic.
No monthly AI costs.

---

## App Launcher

Examples:

```text
Open Spotify
Open Chrome
Open Firefox
Open VS Code
Open Notepad
Open Calculator
```

---

## System Commands

Examples:

```text
Take a screenshot
Show system information
```

Screenshot files are saved automatically.

---

# Installation

## 1. Install Ollama

Download:

https://ollama.com/download

Install the model:

```bash
ollama pull llama3.2
```

Start Ollama:

```bash
ollama serve
```

---

## 2. Download Vosk Model

Download:

https://alphacephei.com/vosk/models

Recommended:

```text
vosk-model-small-en-us-0.15
```

Extract it beside:

```text
jarvis.py
```

Example:

```text
jarvis/
├── jarvis.py
└── vosk-model-small-en-us-0.15/
```

---

## 3. Install Dependencies

```bash
pip install requests
pip install vosk
pip install sounddevice
pip install faster-whisper
pip install pyttsx3
pip install pyaudio
pip install pyautogui
pip install psutil
```

Windows users:

```bash
pip install pipwin
pipwin install pyaudio
```

---

# Run

Start Ollama first:

```bash
ollama serve
```

Then:

```bash
python jarvis.py
```

Expected startup:

```text
Loading Whisper...
Whisper ready

Loading Vosk...
Vosk ready

JARVIS online. Awaiting your command.
Waiting for 'jarvis'
```

---

# How It Works

```text
You say:
"Jarvis"

↓

Wake word detected

↓

JARVIS:
"Yes?"

↓

Records voice

↓

Whisper transcribes

↓

Llama 3.2 generates response

↓

Action parser executes commands

↓

JARVIS speaks response
```

---

# Example Commands

## Applications

```text
Open Spotify
Open Chrome
Open Firefox
Open Calculator
Open Notepad
Open VS Code
```

## General Questions

```text
What is Python?

Explain quantum computing.

Give me ideas for a portfolio project.

How do neural networks work?
```

## System

```text
Take a screenshot

Show system information
```

---

# Project Structure

```text
jarvis/
│
├── jarvis.py
├── README.md
├── .gitignore
│
└── vosk-model-small-en-us-0.15/
```

---

# Planned Features (v1.1+)

* Weather Tool
* News Tool
* Web Search
* Personal Memory
* Reminders
* Calendar Integration
* Spotify Control
* YouTube Control
* Better Voice (ElevenLabs / Coqui)
* GUI Dashboard

---

# Tech Stack

* Python
* Ollama
* Llama 3.2
* Faster-Whisper
* Vosk
* pyttsx3
* PyAudio

---

# License

MIT License

Built for learning, experimentation, and personal productivity.

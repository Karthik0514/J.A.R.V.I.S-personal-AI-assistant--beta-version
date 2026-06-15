# JARVIS — Voice Assistant Setup

## Quick Start

### 1. Get your API keys
- **Anthropic API key**: https://console.anthropic.com/
- **Picovoice API key** (free): https://console.picovoice.ai/

### 2. Set environment variables
```bash
# macOS / Linux
export ANTHROPIC_API_KEY="sk-ant-..."
export PICOVOICE_API_KEY="your-picovoice-key"

# Windows (PowerShell)
$env:ANTHROPIC_API_KEY = "sk-ant-..."
$env:PICOVOICE_API_KEY = "your-picovoice-key"
```

### 3. Install dependencies
```bash
pip install anthropic pvporcupine pvrecorder faster-whisper pyttsx3 pyaudio pyautogui psutil
```

> **Windows users**: If `pyaudio` fails, install it via:
> ```
> pip install pipwin && pipwin install pyaudio
> ```

> **macOS users**: May need `brew install portaudio` first.

### 4. Run JARVIS
```bash
python jarvis.py
```

---

## How It Works

```
You say "Jarvis"  →  wake word detected
JARVIS says "Yes?" →  records your command (6 seconds)
Whisper transcribes → sent to Claude API
Claude responds    →  spoken aloud by TTS
```

---

## Example Commands

| You say | JARVIS does |
|---------|-------------|
| "Open Spotify" | Launches Spotify |
| "Take a screenshot" | Saves screenshot to home folder |
| "Open YouTube in Chrome" | Opens browser to YouTube |
| "What's the CPU usage?" | Reports CPU and RAM |
| "Open my Downloads folder" | Opens file explorer |
| "What's the weather like in Hyderabad?" | Answers via Claude |
| "Set a reminder for 5pm" | Claude responds with suggestion |

---

## Customisation

### Better voice (ElevenLabs)
Replace the `speak()` function in `jarvis.py`:
```python
from elevenlabs import generate, play
def speak(text):
    audio = generate(text=text, voice="Adam", model="eleven_monolingual_v1")
    play(audio)
```

### Change wake word
Edit `WAKE_WORD` in `jarvis.py`. Built-in options:
`alexa`, `americano`, `blueberry`, `bumblebee`, `computer`, `grapefruit`, `grasshopper`, `hey google`, `hey siri`, `jarvis`, `ok google`, `picovoice`, `porcupine`, `terminator`

For a **custom wake word** ("Hey ARIA", your name, etc.) — use Picovoice Console to train one.

### Extend system commands
Add entries to `APP_MAP` in `jarvis.py`:
```python
APP_MAP["notion"] = "notion"
APP_MAP["slack"]  = "slack"
```

### Adjust recording length
Change `duration_seconds=6` in `record_after_wake()` for longer commands.

---

## Upgrade Path

| Feature | Tool |
|---------|------|
| Better STT accuracy | `whisper-large-v3` model or Deepgram API |
| Better voice | ElevenLabs, Azure TTS, or Coqui TTS |
| Smart home control | Home Assistant API |
| Calendar / email | Google API + Claude tool use |
| Always-on memory | SQLite + embeddings (ChromaDB) |
| GUI overlay | PyQt6 or Electron |

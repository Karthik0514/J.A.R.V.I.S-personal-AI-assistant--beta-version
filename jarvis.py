import os
import json
import wave
import tempfile
import subprocess
import platform
import re
from datetime import datetime
from pathlib import Path

import requests
import pyaudio
import pyttsx3
import sounddevice as sd

from vosk import Model, KaldiRecognizer
from faster_whisper import WhisperModel

# ─────────────────────────────────────────────────────────────
# CONFIG
# ─────────────────────────────────────────────────────────────

WHISPER_MODEL = "base"
RECORD_SECONDS = 6
MAX_HISTORY = 20

SYSTEM_PROMPT = """
You are JARVIS.

If the user asks to open an application, you MUST respond with ONLY one line:

ACTION:{"type":"open_app","target":"APPNAME"}

Examples:

ACTION:{"type":"open_app","target":"spotify"}

ACTION:{"type":"open_app","target":"chrome"}

ACTION:{"type":"open_app","target":"notepad"}

Do not explain.
Do not add extra text.
Do not use markdown.

For normal questions, respond normally.
"""
conversation_history = []

# ─────────────────────────────────────────────────────────────
# TTS
# ─────────────────────────────────────────────────────────────

def build_tts():
    engine = pyttsx3.init()

    for voice in engine.getProperty("voices"):
        if "david" in voice.name.lower():
            engine.setProperty("voice", voice.id)
            break

    engine.setProperty("rate", 185)
    engine.setProperty("volume", 0.95)

    return engine


tts_engine = build_tts()


def speak(text):
    clean = re.sub(r"ACTION:\{.*?\}", "", text).strip()

    if not clean:
        return

    print(f"\n🤖 JARVIS: {clean}\n")

    tts_engine.say(clean)
    tts_engine.runAndWait()


# ─────────────────────────────────────────────────────────────
# ACTIONS
# ─────────────────────────────────────────────────────────────

APP_MAP = {
    "notepad": "notepad.exe",
    "calculator": "calc.exe",
    "paint": "mspaint.exe",
    "explorer": "explorer.exe",
    "terminal": "cmd.exe",

    "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",

    "spotify": os.path.expandvars(
        r"C:\Users\LENOVO\AppData\Local\Microsoft\WindowsApps\Spotify.exe"
    ),

    "firefox": r"C:\Program Files\Mozilla Firefox\firefox.exe",

    "vscode": os.path.expandvars(
        r"%LOCALAPPDATA%\Programs\Microsoft VS Code\Code.exe"
    ),
}

def execute_action(action_str):
    print("EXECUTING:", action_str)

    try:
        action = json.loads(action_str)

        atype = action.get("type")
        target = action.get("target", "").lower()

        if atype == "open_app":

            cmd = APP_MAP.get(target)

            if cmd:

                if os.path.exists(cmd):
                    subprocess.Popen(cmd)

                else:
                    subprocess.Popen(
                        f'start "" "{cmd}"',
                        shell=True
                    )

            else:
                subprocess.Popen(
                    f'start "" "{target}"',
                    shell=True
                )

        elif atype == "open_url":
            import webbrowser
            webbrowser.open(action["target"])

    except Exception as e:
        print("Action error:", e)

def handle_actions(response):
    try:
        print("RAW RESPONSE:", response)

        match = re.search(
            r'ACTION:\s*(\{.*?\})',
            response,
            re.DOTALL
        )

        if not match:
            print("No action found")
            return

        action_json = match.group(1)

        print("ACTION FOUND:", action_json)

        execute_action(action_json)

    except Exception as e:
        print("Action parser error:", e)

# ─────────────────────────────────────────────────────────────
# OLLAMA
# ─────────────────────────────────────────────────────────────

def ask_llama(user_text):
    global conversation_history

    conversation_history.append({
        "role": "user",
        "content": user_text
    })

    if len(conversation_history) > MAX_HISTORY * 2:
        conversation_history = conversation_history[-(MAX_HISTORY * 2):]

    prompt = SYSTEM_PROMPT + "\n\n"

    for msg in conversation_history:
        if msg["role"] == "user":
            prompt += f"User: {msg['content']}\n"
        else:
            prompt += f"Assistant: {msg['content']}\n"

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2",
            "prompt": prompt,
            "stream": False
        },
        timeout=300
    )

    response.raise_for_status()

    reply = response.json()["response"]

    conversation_history.append({
        "role": "assistant",
        "content": reply
    })

    return reply


# ─────────────────────────────────────────────────────────────
# WHISPER
# ─────────────────────────────────────────────────────────────

print("⏳ Loading Whisper...")

whisper = WhisperModel(
    WHISPER_MODEL,
    device="cpu",
    compute_type="int8"
)

print("✅ Whisper ready")


def transcribe(path):
    segments, _ = whisper.transcribe(
        path,
        beam_size=5
    )

    return " ".join(
        seg.text for seg in segments
    ).strip()


# ─────────────────────────────────────────────────────────────
# AUDIO RECORDING
# ─────────────────────────────────────────────────────────────

SAMPLE_RATE = 16000
CHUNK = 1024


def record_command(pa):
    stream = pa.open(
        format=pyaudio.paInt16,
        channels=1,
        rate=SAMPLE_RATE,
        input=True,
        frames_per_buffer=CHUNK
    )

    print("🎙 Listening...")

    frames = []

    for _ in range(
        int(SAMPLE_RATE / CHUNK * RECORD_SECONDS)
    ):
        frames.append(
            stream.read(
                CHUNK,
                exception_on_overflow=False
            )
        )

    stream.stop_stream()
    stream.close()

    path = os.path.join(
        tempfile.gettempdir(),
        "jarvis_input.wav"
    )

    with wave.open(path, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(
            b"".join(frames)
        )

    return path


# ─────────────────────────────────────────────────────────────
# WAKE WORD
# ─────────────────────────────────────────────────────────────

print("⏳ Loading Vosk...")

vosk_model = Model(
    "vosk-model-small-en-us-0.15"
)

print("✅ Vosk ready")


def wait_for_jarvis():
    rec = KaldiRecognizer(
        vosk_model,
        16000
    )

    print("\n🟢 Waiting for 'jarvis'")

    with sd.RawInputStream(
        samplerate=16000,
        blocksize=8000,
        dtype="int16",
        channels=1,
    ) as stream:

        while True:
            data, overflowed = stream.read(4000)

            if overflowed:
                continue

            data = bytes(data)

            if rec.AcceptWaveform(data):
                result = json.loads(
                    rec.Result()
                )

                text = result.get(
                    "text",
                    ""
                ).lower()

                if "jarvis" in text:
                    print("\n🔔 Wake word detected!")
                    return


# ─────────────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────────────

def main():
    pa = pyaudio.PyAudio()

    speak(
        "JARVIS online. Awaiting your command."
    )

    try:
        while True:

            wait_for_jarvis()

            speak("Yes?")

            audio_path = record_command(pa)

            user_text = transcribe(audio_path)

            if not user_text:
                speak(
                    "I didn't catch that."
                )
                continue

            print(f"\n👤 You: {user_text}")

            try:
                reply = ask_llama(user_text)

                handle_actions(reply)

                speak(reply)

            except Exception as e:
                print("LLM Error:", e)

                speak(
                    "I encountered an error talking to Ollama."
                )

    except KeyboardInterrupt:
        speak(
            "Shutting down. Goodbye."
        )

    finally:
        pa.terminate()


if __name__ == "__main__":
    main()


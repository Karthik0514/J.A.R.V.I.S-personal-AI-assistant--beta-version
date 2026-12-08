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


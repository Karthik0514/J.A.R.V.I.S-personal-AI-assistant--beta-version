def transcribe(path):
    segments, _ = whisper.transcribe(
        path,
        beam_size=5
    )

    return " ".join(
        seg.text for seg in segments
    ).strip()

# =====================================================
# AI
# =====================================================

OLLAMA_MODEL = "llama3.2"
OLLAMA_URL = "http://localhost:11434/api/generate"

SYSTEM_PROMPT = """
You are J.A.R.V.I.S., an intelligent personal AI assistant.

If the user asks to open an application, respond ONLY with:

ACTION:{"type":"open_app","target":"APPNAME"}

Examples:

ACTION:{"type":"open_app","target":"chrome"}

ACTION:{"type":"open_app","target":"spotify"}

Do not explain.
Do not use markdown.

For everything else, answer normally.
"""

MAX_HISTORY = 20

# =====================================================
# AUDIO
# =====================================================

WHISPER_MODEL = "base"

SAMPLE_RATE = 16000

CHUNK = 1024

RECORD_SECONDS = 6

WAKE_WORD = "jarvis"

# =====================================================
# DEFAULTS
# =====================================================

DEFAULT_CITY = "Hyderabad"

NEWS_COUNTRY = "in"

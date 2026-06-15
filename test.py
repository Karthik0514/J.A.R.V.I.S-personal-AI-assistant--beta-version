import os
from pathlib import Path
import openwakeword

base = Path(openwakeword.__file__).parent
models = base / "resources" / "models"

print("Models directory:", models)

if models.exists():
    for f in models.iterdir():
        print(f.name)
else:
    print("Directory does not exist")
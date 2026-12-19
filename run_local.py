"""PyCharm Run düğmesiyle yerel Streamlit uygulamasını başlatır."""
from pathlib import Path
import subprocess
import sys
from build_native import build

if __name__ == '__main__':
    root=Path(__file__).resolve().parent
    try:
        build()
        subprocess.run([sys.executable,'-m','streamlit','run','app.py'],cwd=root,check=True)
    except KeyboardInterrupt:
        pass

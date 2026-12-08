from pathlib import Path
import subprocess
import sys

if __name__ == "__main__":
    app = Path(__file__).parent / "dashboard.py"
    subprocess.run([sys.executable, "-m", "streamlit", "run", str(app)], check=False)

import subprocess
import sys
import time

api = subprocess.Popen([
    sys.executable, "-m", "uvicorn",
    "api.main:app", "--host", "127.0.0.1", "--port", "8000"
])

time.sleep(3)

frontend = subprocess.Popen([
    sys.executable, "-m", "streamlit",
    "run", "frontend/app.py"
])

try:
    frontend.wait()
finally:
    frontend.terminate()
    api.terminate()
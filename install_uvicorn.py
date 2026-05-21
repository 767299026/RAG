import subprocess
import sys

print(f"Python: {sys.executable}")
print(f"Version: {sys.version}")

# Install uvicorn from official PyPI
print("\nInstalling uvicorn from pypi.org...")
result = subprocess.run(
    [sys.executable, "-m", "pip", "install", "uvicorn", "-i", "https://pypi.org/simple/", "--trusted-host", "pypi.org"],
    capture_output=True, text=True, timeout=120
)
print(f"stdout: {result.stdout[-500:]}")
print(f"stderr: {result.stderr[-500:]}")
print(f"returncode: {result.returncode}")

# Verify
print("\nVerifying uvicorn...")
result = subprocess.run(
    [sys.executable, "-c", "import uvicorn; print('OK:', uvicorn.__version__)"],
    capture_output=True, text=True
)
print(f"stdout: {result.stdout}")
print(f"stderr: {result.stderr}")

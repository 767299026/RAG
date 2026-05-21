import subprocess
import sys

print("Installing sentence-transformers from pypi.org...")
result = subprocess.run(
    [sys.executable, "-m", "pip", "install", "sentence-transformers", "-i", "https://pypi.org/simple/", "--trusted-host", "pypi.org"],
    capture_output=True, text=True, timeout=300
)
print(f"returncode: {result.returncode}")
if result.returncode == 0:
    # Verify
    result = subprocess.run(
        [sys.executable, "-c", "import sentence_transformers; print('OK:', sentence_transformers.__version__)"],
        capture_output=True, text=True
    )
    print(result.stdout)
else:
    print(result.stderr[-500:])

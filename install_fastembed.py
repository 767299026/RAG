import subprocess
import sys

print("Installing fastembed (lightweight alternative)...")
result = subprocess.run(
    [sys.executable, "-m", "pip", "install", "fastembed", "-i", "https://pypi.org/simple/", "--trusted-host", "pypi.org"],
    capture_output=True, text=True, timeout=300
)
print(f"returncode: {result.returncode}")
if result.returncode == 0:
    result = subprocess.run(
        [sys.executable, "-c", "import fastembed; print('OK:', fastembed.__version__)"],
        capture_output=True, text=True
    )
    print(result.stdout)
    print(result.stderr[-300:] if result.stderr else "")
else:
    print(result.stderr[-500:])

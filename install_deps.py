import subprocess
import sys

def install(pkg):
    print(f"Installing {pkg}...")
    result = subprocess.run(
        [sys.executable, "-m", "pip", "install", pkg],
        capture_output=True, text=True, timeout=120
    )
    print(f"  stdout: {result.stdout[-200:]}")
    print(f"  stderr: {result.stderr[-200:]}")
    print(f"  returncode: {result.returncode}")
    return result.returncode

for pkg in ["uvicorn", "httptools", "uvloop"]:
    install(pkg)

# Verify
print("\n--- Verify ---")
result = subprocess.run(
    [sys.executable, "-c", "import uvicorn; print('uvicorn ok:', uvicorn.__version__)"],
    capture_output=True, text=True
)
print(result.stdout)
print(result.stderr)

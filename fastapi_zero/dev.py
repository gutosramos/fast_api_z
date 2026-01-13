import subprocess
import sys


def main():
    subprocess.run(
        [sys.executable, '-m', 'fastapi', 'dev', 'fastapi_zero/app.py'],
        check=True,
    )

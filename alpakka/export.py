# /// script
# requires-python = ">=3.11"
# ///

import subprocess
from pathlib import Path

ALPAKKA_DIR = Path(__file__).resolve().parent

def main():
    subprocess.run(['uv', 'run', str(ALPAKKA_DIR / 'export_blender.py')], check=True)
    subprocess.run(['uv', 'run', str(ALPAKKA_DIR / 'export_b123d.py')], check=True)

if __name__ == '__main__':
    main()

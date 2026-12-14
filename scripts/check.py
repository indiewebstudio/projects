#!/usr/bin/env python3
"""Run all required checks offline; does not rewrite generated files."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def main():
    for script in ['validate.py', 'check_resources.py', 'test_checks.py']:
        subprocess.run([sys.executable, str(ROOT / 'scripts' / script)], cwd=ROOT, check=True)

if __name__ == '__main__':
    main()

# PassGuard

A simple command-line Python program that scores a password, estimates its entropy, detects common weak patterns, and explains how to make it stronger.
## Features

- Checks length, lowercase, uppercase, digits, and symbols
- Estimates password entropy in bits (`length * log2(pool_size)`)
- Checks against common passwords/words in `common.txt`
- Flags keyboard/number sequences, repeated characters, and years (e.g. `2024`)
- Lowers the score when weak patterns are found
- Hides typed passwords using `getpass`

## How to Run

1. Activate the virtual environment:
   ```powershell
   .venv\Scripts\activate
   ```
2. Run the program:
   ```powershell
   python passguard.py
   ```
3. Run the automated tests:
   ```powershell
   pip install pytest
   pytest -v
   ```

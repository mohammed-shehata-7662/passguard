# PassGuard

A simple command-line Python program that scores a password and explains how to make it stronger.

## Legal and Ethical Note

Scanning or attacking systems you do not own or have written permission to test is illegal. This project only runs locally on your own machine to check sample passwords. Never test or enter real passwords when recording demos.

## How to Run

1. Activate the virtual environment:
   ```powershell
   .venv\Scripts\activate
   ```
2. Run the program:
   ```powershell
   python passguard.py
   ```
3. Type a sample password when prompted (it will not be shown on screen) to see its score, strength rating (`Weak`, `Medium`, or `Strong`), and tips.

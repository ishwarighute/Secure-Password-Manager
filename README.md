# Secure Password Manager

## Project Description
A command-line password manager that securely stores website credentials using AES-256-GCM encryption and an SQLite database.

## Features
- AES-256-GCM encryption.
- SQLite database storage.
- PBKDF2 key derivation.
- Master password authentication.
- Failed login lockout.
- Add, list, find and delete commands.
- Hidden password input.

## Technologies Used
- Python
- SQLite
- Cryptography
- AES-256-GCM
- PBKDF2

## Installation

Install dependencies:

pip install -r requirements.txt

## Run

python main.py add google.com username

python main.py list

python main.py find google

python main.py delete 1
# Password Strength Checker 🔒

A cybersecurity tool that evaluates password strength based on multiple security criteria.

## Features

- ✅ Checks password length (minimum 8 characters)
- ✅ Analyzes character variety (uppercase, lowercase, numbers, special characters)
- ✅ Detects common weak passwords
- ✅ Calculates entropy (randomness score)
- ✅ Generates SHA-256 hash (demonstration)
- ✅ Provides security recommendations

## How to Run

### Prerequisites
- Python 3.x installed on your system

### Steps
1. Download or clone this repository
2. Open terminal/command prompt in the project folder
3. Run the program:
   
bash
python password_checker.py

Example output
🔒 PASSWORD STRENGTH CHECKER 🔒
A Cybersecurity Tool
==================================================

📝 Password: ********
📏 Length: 14 characters - Excellent length
🔤 Complexity:
   • Has uppercase
   • Has lowercase
   • Has numbers
   • Has special characters
✅ STRONG - This is a secure password!

Technologies Used
Python 3.x - Core programming language

re - Regular expressions for pattern matching

hashlib - Cryptographic hashing (SHA-256)

Security Note
⚠️ This tool is for educational purposes only.

Passwords are NOT stored anywhere

The SHA-256 hash is generated only for demonstration

Use this tool responsibly

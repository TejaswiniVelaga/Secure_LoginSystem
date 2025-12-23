# Secure Login System with Brute-Force Protection (Python)

## Overview
This project implements a secure, console-based user authentication system in Python with brute-force attack mitigation. It simulates real-world access control mechanisms used in secure systems.

## Features
- Secure password storage using SHA-256 hashing
- Password strength validation
- Account lockout after multiple failed login attempts
- Logging and monitoring of suspicious login activity
- File-based credential storage

## Technologies Used
- Python
- hashlib (password hashing)
- Regular Expressions (password validation)
- File I/O

## How It Works
- Users register with a strong password
- Passwords are hashed before storage
- Failed login attempts are tracked
- Accounts are locked after 3 consecutive failures
- All login activity is logged with timestamps

## How to Run
1. Clone the repository
2. Ensure Python 3 is installed
3. Run:
   ```bash
   python SLS.py

# SecureDropX

SecureDropX is a lightweight cybersecurity project focused on secure file transfer and encrypted storage. The application allows users to safely upload, download, encrypt, and decrypt files using AES-256 encryption while maintaining file integrity with HMAC verification.

The project was built using Python, Flask, and CustomTkinter to demonstrate practical defensive security concepts such as encrypted communication, secure storage, integrity checking, and HTTPS-based client-server interaction.

---

## Features

- AES-256 file encryption
- HMAC-based integrity verification
- Secure encrypted file upload and download
- HTTPS-enabled Flask server
- Encrypted file storage on the server
- User-friendly GUI dashboard
- Activity logging system
- Secure client-server communication workflow

---

## Technologies Used

- Python
- Flask
- CustomTkinter
- Cryptography
- Requests
- HTTPS / TLS

---

## Security Concepts Implemented

SecureDropX demonstrates several important defensive cybersecurity concepts:

- Encryption of sensitive files before transfer
- Protection against file tampering using HMAC
- Secure communication using HTTPS
- Safe encrypted storage of uploaded files
- Basic mitigation against Man-in-the-Middle (MITM) attacks
- Integrity verification before decryption

---

## Project Structure

```bash
SecureDropX/
│
├── client.py
├── crypto_engine.py
├── gui.py
├── server.py
├── files/
├── keys/
├── encrypted/
├── decrypted/
├── logs/
└── server_storage/

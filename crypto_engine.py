import os
import hashlib
import hmac
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


# ==========================================
# Generate AES Key
# ==========================================

def generate_key():

    os.makedirs("keys", exist_ok=True)

    key = AESGCM.generate_key(
        bit_length=256
    )

    with open("keys/aes_key.key", "wb") as file:

        file.write(key)

    print("[+] AES key generated")


# ==========================================
# Load AES Key
# ==========================================

def load_key():

    key_path = "keys/aes_key.key"

    if not os.path.exists(key_path):

        generate_key()

    with open(key_path, "rb") as file:

        return file.read()


# ==========================================
# Encrypt File
# ==========================================

def encrypt_file(input_path, output_path):

    key = load_key()

    aes = AESGCM(key)

    nonce = os.urandom(12)

    with open(input_path, "rb") as file:

        data = file.read()

    encrypted_data = aes.encrypt(
        nonce,
        data,
        None
    )

    os.makedirs(
        os.path.dirname(output_path),
        exist_ok=True
    )

    with open(output_path, "wb") as file:

        file.write(nonce + encrypted_data)

    print("[+] File encrypted successfully")


# ==========================================
# Decrypt File
# ==========================================

def decrypt_file(input_path, output_path):

    key = load_key()

    aes = AESGCM(key)

    with open(input_path, "rb") as file:

        encrypted_content = file.read()

    nonce = encrypted_content[:12]

    encrypted_data = encrypted_content[12:]

    decrypted_data = aes.decrypt(
        nonce,
        encrypted_data,
        None
    )

    os.makedirs(
        os.path.dirname(output_path),
        exist_ok=True
    )

    with open(output_path, "wb") as file:

        file.write(decrypted_data)

    print("[+] File decrypted successfully")


# ==========================================
# Generate HMAC
# ==========================================

def generate_hmac(file_path):

    key = load_key()

    with open(file_path, "rb") as file:

        data = file.read()

    return hmac.new(
        key,
        data,
        hashlib.sha256
    ).hexdigest()


# ==========================================
# Verify HMAC
# ==========================================

def verify_hmac(file_path, original_hmac):

    current_hmac = generate_hmac(file_path)

    return hmac.compare_digest(
        current_hmac,
        original_hmac
    )
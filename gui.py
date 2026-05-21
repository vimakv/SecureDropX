import customtkinter as ctk
from tkinter import filedialog, messagebox
from datetime import datetime
import os

from crypto_engine import (
    encrypt_file,
    decrypt_file,
    generate_hmac,
    verify_hmac
)

from client import (
    upload_file,
    download_file
)


# ==========================================
# GUI SETTINGS
# ==========================================

ctk.set_appearance_mode("dark")

ctk.set_default_color_theme("blue")


# ==========================================
# CREATE REQUIRED FOLDERS
# ==========================================

os.makedirs("logs", exist_ok=True)

os.makedirs("encrypted", exist_ok=True)

os.makedirs("decrypted", exist_ok=True)


# ==========================================
# MAIN WINDOW
# ==========================================

app = ctk.CTk()

app.title("SecureDropX")

app.geometry("850x650")

app.resizable(False, False)


# ==========================================
# GLOBAL VARIABLES
# ==========================================

selected_file = ""


# ==========================================
# SAVE LOGS
# ==========================================

def save_log(message):

    with open("logs/activity.log", "a") as log_file:

        log_file.write(f"{message}\n")


# ==========================================
# STATUS LOGGER
# ==========================================

def add_status(message):

    current_time = datetime.now().strftime("%H:%M:%S")

    formatted_message = f"[{current_time}] {message}"

    status_box.insert(
        "end",
        formatted_message + "\n"
    )

    status_box.see("end")

    save_log(formatted_message)


# ==========================================
# SELECT FILE
# ==========================================

def choose_file():

    global selected_file

    selected_file = filedialog.askopenfilename()

    if selected_file:

        filename = os.path.basename(selected_file)

        file_size = os.path.getsize(selected_file)

        file_label.configure(
            text=f"Selected File: {filename}"
        )

        add_status(f"[+] File selected: {filename}")

        add_status(
            f"[+] File size: {file_size} bytes"
        )


# ==========================================
# ENCRYPT & UPLOAD
# ==========================================

def encrypt_and_upload():

    global selected_file

    if not selected_file:

        add_status("[-] Please select a file first")

        messagebox.showerror(
            "No File Selected",
            "Please select a file first"
        )

        return

    try:

        encrypted_path = "encrypted/sample.enc"

        # Encrypt selected file
        encrypt_file(
            selected_file,
            encrypted_path
        )

        add_status(
            "[+] File encrypted successfully"
        )

        # Generate HMAC
        original_hmac = generate_hmac(
            encrypted_path
        )

        add_status(
            f"[+] HMAC Generated: {original_hmac[:25]}..."
        )

        # Save HMAC
        with open(
            "logs/original_hmac.txt",
            "w"
        ) as hmac_file:

            hmac_file.write(original_hmac)

        add_status(
            "[+] Original HMAC saved"
        )

        # Upload encrypted file
        upload_status = upload_file(
            encrypted_path
        )

        if upload_status:

            add_status(
                "[+] File uploaded to secure server"
            )

            messagebox.showinfo(
                "Upload Complete",
                "Encrypted file uploaded successfully"
            )

        else:

            add_status(
                "[-] Upload failed"
            )

            messagebox.showerror(
                "Upload Failed",
                "Could not upload file"
            )

    except Exception as error:

        add_status(
            f"[-] Error: {str(error)}"
        )

        messagebox.showerror(
            "Error",
            str(error)
        )


# ==========================================
# DOWNLOAD & DECRYPT
# ==========================================

def download_and_decrypt():

    global selected_file

    try:

        # Download encrypted file
        downloaded_path = download_file(
            "sample.enc"
        )

        if not downloaded_path:

            add_status(
                "[-] Download failed"
            )

            return

        add_status(
            "[+] File downloaded successfully"
        )

        # Load original HMAC
        with open(
            "logs/original_hmac.txt",
            "r"
        ) as hmac_file:

            original_hmac = hmac_file.read()

        add_status(
            "[+] Original HMAC loaded"
        )

        # Verify integrity
        integrity_status = verify_hmac(
            downloaded_path,
            original_hmac
        )

        if integrity_status:

            add_status(
                "[+] File integrity verified"
            )

        else:

            add_status(
                "[-] Integrity verification failed"
            )

            messagebox.showwarning(
                "Integrity Failed",
                "File integrity verification failed"
            )

            return

        # Keep original filename
        original_name = os.path.basename(
            selected_file
        )

        decrypted_path = (
            f"decrypted/{original_name}"
        )

        # Decrypt file
        decrypt_file(
            downloaded_path,
            decrypted_path
        )

        add_status(
            "[+] File decrypted successfully"
        )

        add_status(
            f"[+] Output saved to: {decrypted_path}"
        )

        messagebox.showinfo(
            "Download Complete",
            "File downloaded and decrypted successfully"
        )

    except Exception as error:

        add_status(
            f"[-] Error: {str(error)}"
        )

        messagebox.showerror(
            "Error",
            str(error)
        )


# ==========================================
# TITLE
# ==========================================

title = ctk.CTkLabel(
    app,
    text="SecureDropX",
    font=("Arial", 34, "bold")
)

title.pack(pady=20)


# ==========================================
# SUBTITLE
# ==========================================

subtitle = ctk.CTkLabel(
    app,
    text="Secure Encrypted File Transfer & Storage",
    font=("Arial", 16)
)

subtitle.pack(pady=5)


# ==========================================
# FILE LABEL
# ==========================================

file_label = ctk.CTkLabel(
    app,
    text="No file selected",
    font=("Arial", 14)
)

file_label.pack(pady=15)


# ==========================================
# BROWSE BUTTON
# ==========================================

browse_button = ctk.CTkButton(
    app,
    text="Browse File",
    command=choose_file,
    width=260,
    height=45,
    font=("Arial", 14)
)

browse_button.pack(pady=10)


# ==========================================
# ENCRYPT BUTTON
# ==========================================

upload_button = ctk.CTkButton(
    app,
    text="Encrypt & Upload",
    command=encrypt_and_upload,
    width=260,
    height=45,
    font=("Arial", 14)
)

upload_button.pack(pady=10)


# ==========================================
# DOWNLOAD BUTTON
# ==========================================

download_button = ctk.CTkButton(
    app,
    text="Download & Decrypt",
    command=download_and_decrypt,
    width=260,
    height=45,
    font=("Arial", 14)
)

download_button.pack(pady=10)


# ==========================================
# STATUS TITLE
# ==========================================

status_title = ctk.CTkLabel(
    app,
    text="Activity Logs",
    font=("Arial", 18, "bold")
)

status_title.pack(pady=20)


# ==========================================
# STATUS BOX
# ==========================================

status_box = ctk.CTkTextbox(
    app,
    width=760,
    height=260,
    font=("Consolas", 13)
)

status_box.pack(pady=10)


# ==========================================
# START MESSAGE
# ==========================================

add_status(
    "[+] SecureDropX initialized successfully"
)


# ==========================================
# START GUI
# ==========================================

app.mainloop()
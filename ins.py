import tkinter as tk
from tkinter import messagebox, simpledialog
import base64
import os
import json
import time
import pyotp
import qrcode
from PIL import Image, ImageTk
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

# XOR Encryption (Basic Encryption)
def xor_encrypt_decrypt(data, key='K'):
    return ''.join(chr(ord(c) ^ ord(key)) for c in data)

# AES Encryption Class
class AESEncryption:
    def __init__(self, key):
        self.key = key.ljust(32)[:32].encode('utf-8')

    def encrypt(self, data):
        cipher = AES.new(self.key, AES.MODE_EAX)
        ciphertext, tag = cipher.encrypt_and_digest(data.encode('utf-8'))
        return base64.b64encode(cipher.nonce + ciphertext).decode('utf-8')

    def decrypt(self, encrypted_data):
        try:
            raw = base64.b64decode(encrypted_data)
            nonce = raw[:16]
            ciphertext = raw[16:]
            cipher = AES.new(self.key, AES.MODE_EAX, nonce=nonce)
            return cipher.decrypt(ciphertext).decode('utf-8')
        except (ValueError, KeyError) as e:
            return f"Error decrypting: {e}"

# Password Manager Class
class PasswordManager:
    def __init__(self, root):
        self.root = root
        self.root.title("Secure Password Manager")
        
        self.encryption = AESEncryption("my_secure_key")
        self.passwords = self.load_passwords()
        
        # Generate a new MFA secret each time the application starts
        self.secret = pyotp.random_base32()
        
        # Initialize TOTP with the new secret
        self.totp = pyotp.TOTP(self.secret)
        self.attempts = 0
        self.lock_time = 0

        # UI Elements
        tk.Label(root, text="Website:").grid(row=0, column=0, padx=10, pady=5)
        tk.Label(root, text="Username:").grid(row=1, column=0, padx=10, pady=5)
        tk.Label(root, text="Password:").grid(row=2, column=0, padx=10, pady=5)

        self.website_entry = tk.Entry(root)
        self.website_entry.grid(row=0, column=1, padx=10, pady=5)
        
        self.username_entry = tk.Entry(root)
        self.username_entry.grid(row=1, column=1, padx=10, pady=5)
        
        self.password_entry = tk.Entry(root, show="*")
        self.password_entry.grid(row=2, column=1, padx=10, pady=5)

        tk.Button(root, text="Save Password", command=self.save_password).grid(row=3, column=0, columnspan=2, pady=10)
        tk.Button(root, text="Retrieve Password", command=self.retrieve_password).grid(row=4, column=0, columnspan=2, pady=10)

        # Display QR Code for MFA
        self.mfa_label = tk.Label(root)
        self.mfa_label.grid(row=5, column=0, columnspan=2, pady=10)
        self.generate_mfa_qr()

    # Load Passwords from a JSON file
    def load_passwords(self):
        if os.path.exists("passwords.json"):
            with open("passwords.json", "r") as f:
                return json.load(f)
        return {}

    # Save Password to JSON with AES Encryption
    def save_password(self):
        website = self.website_entry.get()
        username = self.username_entry.get()
        password = self.password_entry.get()

        if not website or not username or not password:
            messagebox.showwarning("Input Error", "All fields are required!")
            return

        encrypted_password = self.encryption.encrypt(password)

        self.passwords[website] = {
            "username": xor_encrypt_decrypt(username, 'K'),  # Basic XOR
            "password": encrypted_password
        }

        with open("passwords.json", "w") as f:
            json.dump(self.passwords, f)

        messagebox.showinfo("Success", f"Password for '{website}' saved successfully!")

    # Retrieve Password with MFA Check
    def retrieve_password(self):
        if self.attempts >= 3 and time.time() - self.lock_time < 60:
            messagebox.showerror("Locked Out", "Too many failed attempts. Try again later.")
            return

        website = self.website_entry.get()

        if website not in self.passwords:
            messagebox.showerror("Error", "Website not found!")
            return

        expected_mfa_code = self.totp.now()
        mfa_code = simpledialog.askstring("MFA Verification", "Enter MFA Code (Check QR):")

        if mfa_code != expected_mfa_code:
            self.attempts += 1
            if self.attempts >= 3:
                self.lock_time = time.time()
            messagebox.showerror("Error", "Invalid MFA Code!")
            return

        # Retrieve and Decrypt
        encrypted_data = self.passwords[website]
        username = xor_encrypt_decrypt(encrypted_data["username"], 'K')
        password = self.encryption.decrypt(encrypted_data["password"])

        messagebox.showinfo("Password Retrieved", f"Website: {website}\nUsername: {username}\nPassword: {password}")

    # Generate MFA QR Code
    def generate_mfa_qr(self):
        uri = self.totp.provisioning_uri(name="User ", issuer_name="SecurePasswordManager")
        qr = qrcode.make(uri)
        qr.save("mfa_qr.png")

        img = Image.open("mfa_qr.png")
        img = img.resize((150, 150))
        img = ImageTk.PhotoImage(img)

        self.mfa_label.config(image=img)
        self.mfa_label.image = img

# Run the GUI
if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordManager(root)
    root.mainloop()
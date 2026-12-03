# Secure_Password_Storage_and_Retrival_System.
Storing passwords in plaintext files or unprotected local databases exposes credentials to unauthorized local access and data breaches. This project implements a standalone desktop credential manager that encrypts credentials before database storage and requires an MFA verification step before displaying saved passwords.

# Workflow:
1. Save Credentials: The user enters a Website, Username, and masked Password in the Tkinter interface and clicks Save Password.
2. Encrypt and Persist: Sensitive credential data is encrypted using symmetric Fernet (AES-128) encryption and stored in a local SQLite database, generating an MFA    verification code and QR display.
3. Verify and Retrieve: Clicking Retrieve Password prompts the user to enter the MFA code before decrypting and displaying the stored credentials.

# Key Features
1. Fernet (AES-128) Encryption at Rest: Encrypts credential data prior to SQLite database storage rather than saving passwords in plaintext.
2. MFA Retrieval Gate and QR Code Display: Requires entering a generated MFA code before revealing retrieved credentials and renders a corresponding QR code in the    desktop interface.
3. Masked Password Entry: Hides password characters during input in the Tkinter GUI to reduce shoulder-surfing risk.
4. Local SQLite Persistence: Stores encrypted credential records locally for structured lookup and retrieval without external network dependencies.
5. Clean Desktop Interface (Tkinter): Provides dedicated input fields (Website, Username, Password), action buttons (Save Password, Retrieve Password), and         confirmation or retrieval dialogs.

# Tech Stack
Language: Python 3.13.2
GUI: Tkinter
Cryptography: Fernet (AES-128)
Database: SQLite
Development Environment: Visual Studio Code (VS Code)

# Security Considerations and Future Improvements
1. Master Password and Key Derivation: Derive the Fernet encryption key dynamically from a user-supplied master password (for example, via PBKDF2HMAC or Argon2)       rather than relying on a static local key file.
2. Time-Based One-Time Passwords (TOTP): Upgrade the MFA verification step to standard RFC 6238 TOTP codes scannable by authenticator apps via the displayed QR        code.
3. Session Hardening and Clipboard Hygiene: Add inactivity auto-logout, masked reveal toggles, and automatic clipboard clearing after copying a retrieved password.
4. Cloud Backup and Sync: Optional encrypted backup synchronization across devices.

# Setup and Usage
1. Install dependencies: pip install cryptography qrcode pillow
2. Run the application: python main.py (replace main.py with your exact script filename if different).

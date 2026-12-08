"""Re-encrypt the participant data for the password-protected site.

Usage:  python encrypt.py participants.json
It asks for the password (never stored in the repository) and writes data.enc.js.
Requires: pip install cryptography
"""
import sys, json, os, base64, getpass
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

src = sys.argv[1] if len(sys.argv) > 1 else "participants.json"
rows = json.load(open(src, encoding="utf-8"))
pw = getpass.getpass("Password: ").encode()
if pw != getpass.getpass("Repeat password: ").encode():
    sys.exit("Passwords do not match.")
salt, iv, it = os.urandom(16), os.urandom(12), 600000
key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=it).derive(pw)
ct = AESGCM(key).encrypt(iv, json.dumps(rows, ensure_ascii=False).encode(), None)
b = lambda x: base64.b64encode(x).decode()
with open("data.enc.js", "w", encoding="utf-8") as f:
    f.write("// Encrypted participant data (AES-256-GCM, key from PBKDF2-SHA256). Regenerate with encrypt.py.\n")
    f.write("window.ENCRYPTED = " + json.dumps({"v": 1, "kdf": "PBKDF2-SHA256", "iter": it, "salt": b(salt), "iv": b(iv), "ct": b(ct)}) + ";\n")
print(f"Wrote data.enc.js with {len(rows)} participants.")

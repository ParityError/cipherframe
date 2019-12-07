from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.backends import default_backend

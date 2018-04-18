    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def __init__(self, master_key: bytes):
from cryptography.hazmat.backends import default_backend
tag = hmac_sha256(mac_key, ciphertext)

IV_LEN = 12

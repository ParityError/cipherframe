    def __init__(self, key: bytes):
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.backends import default_backend
from hashlib import sha256, sha512, blake2b

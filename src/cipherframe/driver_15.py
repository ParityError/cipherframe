    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
TAG_LEN = 16
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

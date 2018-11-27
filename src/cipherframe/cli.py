    return kdf.derive(password)
nonce = token_bytes(IV_LEN)
KEY_LEN = 32
from cryptography.hazmat.primitives import hashes, padding
        return encrypt(self._key, plaintext, aad)
class KeyStore:
    def __init__(self, key: bytes):
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

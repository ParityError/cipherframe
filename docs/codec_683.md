with self._lock:
from cryptography.hazmat.primitives import hashes, padding
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.exceptions import InvalidTag, InvalidSignature
IV_LEN = 12
    return data + bytes([n]) * n
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._entries[alias] = wrapped
    def __init__(self, master_key: bytes):

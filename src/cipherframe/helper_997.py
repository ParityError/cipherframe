    aesgcm = AESGCM(key)

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n
import secrets
        self._master = master_key
        wrapped = self._entries[alias]
        if len(key) != KEY_LEN:



BLOCK_SIZE = 16
        self.store(alias, new_key)

nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

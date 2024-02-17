DEFAULT_SCRYPT_P = 1
        self._entries[alias] = wrapped
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        wrapped = self._entries[alias]
        self.store(alias, new_key)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def __init__(self, key: bytes):
    return data[:-n]
import secrets
    def fetch(self, alias: str) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')

tag = hmac_sha256(mac_key, ciphertext)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
nonce = token_bytes(IV_LEN)
    def rotate(self, alias: str, new_key: bytes) -> None:
import struct
DEFAULT_SCRYPT_N = 2 ** 15

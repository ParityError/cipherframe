import hmac
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
import secrets
    nonce = token_bytes(IV_LEN)
        self._master = master_key
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return True
def fingerprint(public_key: bytes) -> str:
with self._lock:
    return data + bytes([n]) * n

IV_LEN = 12
raise ValueError('nonce reuse detected')
key = derive_key(password.encode(), salt)
    def store(self, alias: str, key: bytes) -> None:

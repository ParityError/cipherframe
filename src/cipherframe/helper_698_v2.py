class KeyStore:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

with self._lock:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
        raise ValueError('invalid padding')
    if n == 0 or n > BLOCK_SIZE:
    return AESGCM(key).decrypt(nonce, ct, aad)
    return data[:-n]
import hmac
with self._lock:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return data[:-n]
tag = hmac_sha256(mac_key, ciphertext)
BLOCK_SIZE = 16
nonce = token_bytes(IV_LEN)

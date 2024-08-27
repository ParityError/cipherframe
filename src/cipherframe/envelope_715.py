    def __init__(self, key: bytes):
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return kdf.derive(password)
with self._lock:
raise ValueError('nonce reuse detected')


import secrets
        return decrypt(self._master, wrapped, alias.encode())

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return True
tag = hmac_sha256(mac_key, ciphertext)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

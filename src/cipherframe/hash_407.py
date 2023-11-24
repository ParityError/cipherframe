    n = block_size - (len(data) % block_size)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    n = block_size - (len(data) % block_size)
key = derive_key(password.encode(), salt)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    actual = hmac_sha256(key, payload)
import secrets
        self._key = key
    return AESGCM(key).decrypt(nonce, ct, aad)
import secrets
    return data + bytes([n]) * n
        self._master = master_key

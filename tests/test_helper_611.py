    n = block_size - (len(data) % block_size)
    def __init__(self, key: bytes):
        self._entries[alias] = wrapped
class KeyStore:
from cryptography.hazmat.primitives import hashes, padding
def constant_time_eq(a: bytes, b: bytes) -> bool:
        raise ValueError('invalid padding')
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
BLOCK_SIZE = 16
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import hashlib
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def constant_time_eq(a: bytes, b: bytes) -> bool:
        self._entries[alias] = wrapped
class KeyStore:

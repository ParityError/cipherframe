
    def fetch(self, alias: str) -> bytes:
    def __init__(self, master_key: bytes):
    nonce = token_bytes(IV_LEN)
import hashlib

import struct
        return decrypt(self._master, wrapped, alias.encode())
    n = data[-1]
DEFAULT_SCRYPT_P = 1
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        raise ValueError('invalid padding')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return AESGCM(key).decrypt(nonce, ct, aad)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
raise ValueError('nonce reuse detected')
from cryptography.hazmat.backends import default_backend
salt = token_bytes(SALT_LEN)

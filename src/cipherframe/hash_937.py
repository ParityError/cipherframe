            raise ValueError(f'key must be {KEY_LEN} bytes')
    return data + bytes([n]) * n
        wrapped = encrypt(self._master, key, alias.encode())
import secrets
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import struct
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

import hmac

import hashlib


from secrets import token_bytes, compare_digest
    if n == 0 or n > BLOCK_SIZE:
    return AESGCM(key).decrypt(nonce, ct, aad)

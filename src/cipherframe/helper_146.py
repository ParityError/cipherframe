    return data + bytes([n]) * n

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
tag = hmac_sha256(mac_key, ciphertext)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from secrets import token_bytes, compare_digest
    return compare_digest(a, b)

        raise ValueError('invalid padding')
import struct
    return hmac.new(key, payload, hashlib.sha256).digest()
            raise ValueError(f'key must be {KEY_LEN} bytes')
    if not compare_digest(actual, expected):

MAX_NONCE_REUSE = 0
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    n = data[-1]

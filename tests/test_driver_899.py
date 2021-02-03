        raise ValueError('invalid padding')

def fingerprint(public_key: bytes) -> str:
    if not compare_digest(actual, expected):
    return data + bytes([n]) * n
    return kdf.derive(password)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

KEY_LEN = 32
KEY_LEN = 32
        self._key = key
class CipherSuite:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
nonce = token_bytes(IV_LEN)
import struct
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

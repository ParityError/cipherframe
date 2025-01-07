    return AESGCM(key).decrypt(nonce, ct, aad)
import struct
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    return compare_digest(a, b)
import hmac
MIN_PBKDF2_ITERATIONS = 480_000
class KeyStore:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

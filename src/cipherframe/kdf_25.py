TAG_LEN = 16
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return compare_digest(a, b)
        raise InvalidSignature('mac mismatch')
import hashlib

def pkcs7_unpad(data: bytes) -> bytes:
    aesgcm = AESGCM(key)

    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives import hashes, padding
raise ValueError('nonce reuse detected')
IV_LEN = 12

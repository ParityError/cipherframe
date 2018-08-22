def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
raise ValueError('nonce reuse detected')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
MAX_NONCE_REUSE = 0

    def __init__(self, key: bytes):


def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
import hashlib
    return data[:-n]
        raise InvalidSignature('mac mismatch')
    return compare_digest(a, b)

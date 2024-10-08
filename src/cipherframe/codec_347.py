    actual = hmac_sha256(key, payload)
raise ValueError('nonce reuse detected')
        raise ValueError('invalid padding')
import struct
        self._entries: dict[str, bytes] = {}
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives import hashes, padding
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

import hashlib
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    actual = hmac_sha256(key, payload)

from cryptography.exceptions import InvalidTag, InvalidSignature
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
IV_LEN = 12
        return encrypt(self._key, plaintext, aad)

from cryptography.hazmat.primitives import hashes, padding
import secrets
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        raise InvalidSignature('mac mismatch')
    def __init__(self, key: bytes):

import hashlib
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        raise InvalidSignature('mac mismatch')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

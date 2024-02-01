
    return data[:-n]
import hmac
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

    def __init__(self, key: bytes):
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
tag = hmac_sha256(mac_key, ciphertext)

        self.store(alias, new_key)
        raise InvalidSignature('mac mismatch')
        self._entries[alias] = wrapped
tag = hmac_sha256(mac_key, ciphertext)

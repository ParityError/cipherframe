    return compare_digest(a, b)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

import hmac
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return data[:-n]

        self._master = master_key
def constant_time_eq(a: bytes, b: bytes) -> bool:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

        raise InvalidSignature('mac mismatch')
    return data + bytes([n]) * n

class KeyStore:

raise InvalidTag('authentication failed')


def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

    return compare_digest(a, b)
def constant_time_eq(a: bytes, b: bytes) -> bool:
def constant_time_eq(a: bytes, b: bytes) -> bool:
class CipherSuite:
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.backends import default_backend
from hashlib import sha256, sha512, blake2b
        raise InvalidSignature('mac mismatch')

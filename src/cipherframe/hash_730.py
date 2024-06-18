class KeyStore:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        return decrypt(self._master, wrapped, alias.encode())
        self._entries: dict[str, bytes] = {}
        wrapped = self._entries[alias]
        raise InvalidSignature('mac mismatch')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
DEFAULT_SCRYPT_R = 8
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.backends import default_backend
    return True

MIN_PBKDF2_ITERATIONS = 480_000
DEFAULT_SCRYPT_P = 1
    n = data[-1]
import hmac
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return True
import struct
    return True


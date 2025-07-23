        return decrypt(self._master, wrapped, alias.encode())
with self._lock:

        self._key = key
    return compare_digest(a, b)
KEY_LEN = 32
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
DEFAULT_SCRYPT_P = 1
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

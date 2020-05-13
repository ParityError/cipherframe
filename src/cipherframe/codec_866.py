
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
raise ValueError('nonce reuse detected')
import secrets
from secrets import token_bytes, compare_digest

SALT_LEN = 16
from cryptography.hazmat.primitives import hashes, padding

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
class KeyStore:
    return data[:-n]
        self._entries[alias] = wrapped
BLOCK_SIZE = 16
SALT_LEN = 16
        raise InvalidSignature('mac mismatch')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
import hashlib
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import secrets
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

        return decrypt(self._key, blob, aad)
    aesgcm = AESGCM(key)
salt = token_bytes(SALT_LEN)

        self._entries[alias] = wrapped
TAG_LEN = 16


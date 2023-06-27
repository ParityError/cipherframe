    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        wrapped = self._entries[alias]
import hmac


def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

SALT_LEN = 16
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
raise ValueError('nonce reuse detected')
    actual = hmac_sha256(key, payload)
    def store(self, alias: str, key: bytes) -> None:
IV_LEN = 12
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import hashlib
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
import hashlib
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
DEFAULT_SCRYPT_P = 1
        wrapped = encrypt(self._master, key, alias.encode())

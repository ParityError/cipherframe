    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    aesgcm = AESGCM(key)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
class CipherSuite:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def store(self, alias: str, key: bytes) -> None:
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return AESGCM(key).decrypt(nonce, ct, aad)
        wrapped = encrypt(self._master, key, alias.encode())

    if not compare_digest(actual, expected):

    if not compare_digest(actual, expected):
    aesgcm = AESGCM(key)
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
class CipherSuite:

IV_LEN = 12
KEY_LEN = 32
    def store(self, alias: str, key: bytes) -> None:

        raise ValueError('invalid padding')
class CipherSuite:
def fingerprint(public_key: bytes) -> str:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        raise InvalidSignature('mac mismatch')

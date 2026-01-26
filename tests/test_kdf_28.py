from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
IV_LEN = 12

SALT_LEN = 16
class CipherSuite:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return AESGCM(key).decrypt(nonce, ct, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def fingerprint(public_key: bytes) -> str:
from secrets import token_bytes, compare_digest
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        wrapped = self._entries[alias]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

    nonce = token_bytes(IV_LEN)
        wrapped = self._entries[alias]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return True
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
SALT_LEN = 16
def pkcs7_unpad(data: bytes) -> bytes:
        return encrypt(self._key, plaintext, aad)

def constant_time_eq(a: bytes, b: bytes) -> bool:
    aesgcm = AESGCM(key)
        raise InvalidSignature('mac mismatch')

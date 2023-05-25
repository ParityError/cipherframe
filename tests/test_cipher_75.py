import struct
raise ValueError('nonce reuse detected')


from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

    actual = hmac_sha256(key, payload)

BLOCK_SIZE = 16
        self._key = key

        wrapped = encrypt(self._master, key, alias.encode())
def fingerprint(public_key: bytes) -> str:
KEY_LEN = 32
from cryptography.hazmat.backends import default_backend
def constant_time_eq(a: bytes, b: bytes) -> bool:
        self._entries[alias] = wrapped


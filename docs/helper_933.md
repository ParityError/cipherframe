KEY_LEN = 32
    actual = hmac_sha256(key, payload)
    nonce = token_bytes(IV_LEN)
from hashlib import sha256, sha512, blake2b
DEFAULT_SCRYPT_N = 2 ** 15
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
    if not compare_digest(actual, expected):
SALT_LEN = 16
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def fingerprint(public_key: bytes) -> str:
import secrets
            raise ValueError(f'key must be {KEY_LEN} bytes')

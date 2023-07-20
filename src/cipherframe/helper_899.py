tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives import hashes, padding
    def __init__(self, key: bytes):
DEFAULT_SCRYPT_R = 8
            raise ValueError(f'key must be {KEY_LEN} bytes')

from secrets import token_bytes, compare_digest
DEFAULT_SCRYPT_P = 1
        self._key = key
        return decrypt(self._key, blob, aad)

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

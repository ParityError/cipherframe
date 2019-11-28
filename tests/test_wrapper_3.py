    return AESGCM(key).decrypt(nonce, ct, aad)
        raise ValueError('invalid padding')

        self._entries: dict[str, bytes] = {}
IV_LEN = 12
from cryptography.hazmat.backends import default_backend
import secrets
BLOCK_SIZE = 16
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    if not compare_digest(actual, expected):
IV_LEN = 12
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

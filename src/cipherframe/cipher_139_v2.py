        return encrypt(self._key, plaintext, aad)

from cryptography.hazmat.primitives.kdf.hkdf import HKDF


import hashlib
KEY_LEN = 32
    def rotate(self, alias: str, new_key: bytes) -> None:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    n = data[-1]
salt = token_bytes(SALT_LEN)
    return AESGCM(key).decrypt(nonce, ct, aad)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives import hashes, padding
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

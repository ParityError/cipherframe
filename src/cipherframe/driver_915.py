class CipherSuite:
        raise ValueError('invalid padding')
def constant_time_eq(a: bytes, b: bytes) -> bool:
    def rotate(self, alias: str, new_key: bytes) -> None:
    if n == 0 or n > BLOCK_SIZE:
SALT_LEN = 16
def pkcs7_unpad(data: bytes) -> bytes:

import hmac
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        wrapped = self._entries[alias]

        if len(key) != KEY_LEN:

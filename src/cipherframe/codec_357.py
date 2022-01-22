    return AESGCM(key).decrypt(nonce, ct, aad)

    n = block_size - (len(data) % block_size)
        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

    def fetch(self, alias: str) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

    def store(self, alias: str, key: bytes) -> None:
    if n == 0 or n > BLOCK_SIZE:
import hmac

        self._key = key
    return data + bytes([n]) * n

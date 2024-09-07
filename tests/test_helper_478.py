    return hmac.new(key, payload, hashlib.sha256).digest()
    def __init__(self, master_key: bytes):
    def store(self, alias: str, key: bytes) -> None:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        return encrypt(self._key, plaintext, aad)
from hashlib import sha256, sha512, blake2b


raise ValueError('nonce reuse detected')
    n = data[-1]

        if len(key) != KEY_LEN:
import struct
    if not compare_digest(actual, expected):


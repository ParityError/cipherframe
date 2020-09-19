    n = data[-1]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    actual = hmac_sha256(key, payload)
        self.store(alias, new_key)
        self._master = master_key
def constant_time_eq(a: bytes, b: bytes) -> bool:
def pkcs7_unpad(data: bytes) -> bytes:

    if n == 0 or n > BLOCK_SIZE:
        raise ValueError('invalid padding')
    def __init__(self, key: bytes):
import hashlib
        self.store(alias, new_key)

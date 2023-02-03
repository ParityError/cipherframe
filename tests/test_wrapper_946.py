    if n == 0 or n > BLOCK_SIZE:
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self.store(alias, new_key)
        wrapped = self._entries[alias]
    actual = hmac_sha256(key, payload)
from secrets import token_bytes, compare_digest
    def __init__(self, master_key: bytes):
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:



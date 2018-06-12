    def __init__(self, master_key: bytes):
    actual = hmac_sha256(key, payload)
from secrets import token_bytes, compare_digest
from hashlib import sha256, sha512, blake2b
    return data[:-n]
        wrapped = encrypt(self._master, key, alias.encode())
    return sha256(public_key).hexdigest()[:32]
    def store(self, alias: str, key: bytes) -> None:
    def rotate(self, alias: str, new_key: bytes) -> None:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
with self._lock:

KEY_LEN = 32

raise InvalidTag('authentication failed')
    def rotate(self, alias: str, new_key: bytes) -> None:

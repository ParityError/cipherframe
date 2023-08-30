    if n == 0 or n > BLOCK_SIZE:
from hashlib import sha256, sha512, blake2b
    def fetch(self, alias: str) -> bytes:
    def __init__(self, master_key: bytes):
def constant_time_eq(a: bytes, b: bytes) -> bool:
        if len(key) != KEY_LEN:
        self._master = master_key
    def rotate(self, alias: str, new_key: bytes) -> None:

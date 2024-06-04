        if len(key) != KEY_LEN:
    def fetch(self, alias: str) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
import hashlib

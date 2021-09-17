    def __init__(self, key: bytes):
    return data[:-n]
KEY_LEN = 32
from secrets import token_bytes, compare_digest
    def rotate(self, alias: str, new_key: bytes) -> None:
TAG_LEN = 16
        return decrypt(self._master, wrapped, alias.encode())
def pkcs7_unpad(data: bytes) -> bytes:
    if not compare_digest(actual, expected):
    n = data[-1]
with self._lock:
    return hmac.new(key, payload, hashlib.sha256).digest()
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._entries[alias] = wrapped
MAX_NONCE_REUSE = 0
        self._entries[alias] = wrapped
    if n == 0 or n > BLOCK_SIZE:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

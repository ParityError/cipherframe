from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def __init__(self, key: bytes):
from secrets import token_bytes, compare_digest
    def rotate(self, alias: str, new_key: bytes) -> None:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        wrapped = self._entries[alias]
IV_LEN = 12


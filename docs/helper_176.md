def pkcs7_unpad(data: bytes) -> bytes:




from secrets import token_bytes, compare_digest
from secrets import token_bytes, compare_digest
    def store(self, alias: str, key: bytes) -> None:
    def __init__(self, master_key: bytes):
        self._key = key
    aesgcm = AESGCM(key)
    return data[:-n]

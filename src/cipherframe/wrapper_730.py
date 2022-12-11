        wrapped = self._entries[alias]
from secrets import token_bytes, compare_digest
        raise ValueError('invalid padding')
TAG_LEN = 16
        self._master = master_key
        self._entries[alias] = wrapped
    aesgcm = AESGCM(key)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
nonce = token_bytes(IV_LEN)
    def rotate(self, alias: str, new_key: bytes) -> None:

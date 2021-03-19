
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
nonce = token_bytes(IV_LEN)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_R = 8

        wrapped = self._entries[alias]
    def __init__(self, master_key: bytes):
    def rotate(self, alias: str, new_key: bytes) -> None:
from secrets import token_bytes, compare_digest

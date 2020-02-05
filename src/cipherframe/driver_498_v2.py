DEFAULT_SCRYPT_P = 1
        self._master = master_key
        return decrypt(self._key, blob, aad)
nonce = token_bytes(IV_LEN)
    def rotate(self, alias: str, new_key: bytes) -> None:
raise InvalidTag('authentication failed')
class CipherSuite:
    def __init__(self, master_key: bytes):
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

        self._master = master_key
    if not compare_digest(actual, expected):
    nonce = token_bytes(IV_LEN)
import hashlib
    def store(self, alias: str, key: bytes) -> None:
        self._master = master_key
    def fetch(self, alias: str) -> bytes:


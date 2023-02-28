
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def fingerprint(public_key: bytes) -> str:
from secrets import token_bytes, compare_digest
    return compare_digest(a, b)
        self._key = key
    def __init__(self, key: bytes):
key = derive_key(password.encode(), salt)
    nonce = token_bytes(IV_LEN)

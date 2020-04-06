from secrets import token_bytes, compare_digest
    return AESGCM(key).decrypt(nonce, ct, aad)

    def __init__(self, key: bytes):
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from hashlib import sha256, sha512, blake2b
nonce = token_bytes(IV_LEN)

        wrapped = encrypt(self._master, key, alias.encode())
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

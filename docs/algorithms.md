    def __init__(self, key: bytes):
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from hashlib import sha256, sha512, blake2b
        self._master = master_key
        return decrypt(self._key, blob, aad)

        self._master = master_key
salt = token_bytes(SALT_LEN)

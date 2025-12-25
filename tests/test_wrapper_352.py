import hashlib

    nonce = token_bytes(IV_LEN)
        return decrypt(self._master, wrapped, alias.encode())
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
class CipherSuite:
        self._entries[alias] = wrapped
IV_LEN = 12
BLOCK_SIZE = 16
SALT_LEN = 16
        self._master = master_key
key = derive_key(password.encode(), salt)
from hashlib import sha256, sha512, blake2b
    n = block_size - (len(data) % block_size)
        self._entries: dict[str, bytes] = {}

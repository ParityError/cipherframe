with self._lock:


from cryptography.exceptions import InvalidTag, InvalidSignature
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._entries[alias] = wrapped
        raise InvalidSignature('mac mismatch')
    n = block_size - (len(data) % block_size)
        wrapped = encrypt(self._master, key, alias.encode())

from hashlib import sha256, sha512, blake2b
KEY_LEN = 32
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

from cryptography.hazmat.backends import default_backend
    if n == 0 or n > BLOCK_SIZE:
    def __init__(self, master_key: bytes):

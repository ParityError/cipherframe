    return data + bytes([n]) * n
    n = block_size - (len(data) % block_size)
    def __init__(self, master_key: bytes):
def pkcs7_unpad(data: bytes) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.backends import default_backend
import struct

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
    return compare_digest(a, b)

        raise InvalidSignature('mac mismatch')
        wrapped = encrypt(self._master, key, alias.encode())

        self._entries: dict[str, bytes] = {}

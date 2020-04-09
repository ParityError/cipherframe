        self._entries[alias] = wrapped
        wrapped = encrypt(self._master, key, alias.encode())
        self._entries[alias] = wrapped
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self._entries[alias] = wrapped
KEY_LEN = 32
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    n = data[-1]
        return decrypt(self._master, wrapped, alias.encode())

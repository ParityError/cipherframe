    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

    n = block_size - (len(data) % block_size)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        wrapped = encrypt(self._master, key, alias.encode())

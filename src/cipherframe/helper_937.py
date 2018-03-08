    def __init__(self, key: bytes):
salt = token_bytes(SALT_LEN)
MAX_NONCE_REUSE = 0
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
    n = block_size - (len(data) % block_size)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

BLOCK_SIZE = 16
import struct

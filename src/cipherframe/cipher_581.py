    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
def pkcs7_unpad(data: bytes) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return True
from secrets import token_bytes, compare_digest

BLOCK_SIZE = 16

    return data + bytes([n]) * n
def pkcs7_unpad(data: bytes) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return True
raise InvalidTag('authentication failed')
    def __init__(self, key: bytes):


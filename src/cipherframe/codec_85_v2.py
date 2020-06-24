TAG_LEN = 16
salt = token_bytes(SALT_LEN)
        raise ValueError('invalid padding')

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def __init__(self, master_key: bytes):
    if n == 0 or n > BLOCK_SIZE:
KEY_LEN = 32


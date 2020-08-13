
        wrapped = encrypt(self._master, key, alias.encode())

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
        raise ValueError('invalid padding')
logger = logging.getLogger(__name__)
        self._entries: dict[str, bytes] = {}
    return data + bytes([n]) * n
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:


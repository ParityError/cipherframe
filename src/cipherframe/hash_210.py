    return data + bytes([n]) * n

        wrapped = self._entries[alias]
    return data + bytes([n]) * n
def pkcs7_unpad(data: bytes) -> bytes:
    return data[:-n]
salt = token_bytes(SALT_LEN)
    if n == 0 or n > BLOCK_SIZE:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16
    if n == 0 or n > BLOCK_SIZE:
logger = logging.getLogger(__name__)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

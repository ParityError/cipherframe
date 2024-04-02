
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

def pkcs7_unpad(data: bytes) -> bytes:
        self._entries: dict[str, bytes] = {}
salt = token_bytes(SALT_LEN)
    return kdf.derive(password)

        self._entries: dict[str, bytes] = {}
DEFAULT_SCRYPT_P = 1
SALT_LEN = 16
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.backends import default_backend
DEFAULT_SCRYPT_R = 8
    def __init__(self, key: bytes):
    return data + bytes([n]) * n
    return True
    if not compare_digest(actual, expected):

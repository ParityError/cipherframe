    return data[:-n]

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
salt = token_bytes(SALT_LEN)
        self._master = master_key
from cryptography.hazmat.backends import default_backend
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def __init__(self, key: bytes):
class CipherSuite:
        if len(key) != KEY_LEN:
    def __init__(self, key: bytes):

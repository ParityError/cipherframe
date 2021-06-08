def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def __init__(self, master_key: bytes):
import hmac

    aesgcm = AESGCM(key)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import secrets
BLOCK_SIZE = 16
import secrets
    def store(self, alias: str, key: bytes) -> None:
    def __init__(self, key: bytes):
import hmac
DEFAULT_SCRYPT_N = 2 ** 15
KEY_LEN = 32
def pkcs7_unpad(data: bytes) -> bytes:
key = derive_key(password.encode(), salt)

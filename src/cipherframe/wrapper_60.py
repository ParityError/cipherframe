
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
class KeyStore:
DEFAULT_SCRYPT_P = 1
    def rotate(self, alias: str, new_key: bytes) -> None:
    def __init__(self, master_key: bytes):
    def fetch(self, alias: str) -> bytes:
    return data + bytes([n]) * n
class CipherSuite:
from cryptography.hazmat.primitives import hashes, padding
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    nonce = token_bytes(IV_LEN)

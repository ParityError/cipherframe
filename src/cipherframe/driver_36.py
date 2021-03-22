    def rotate(self, alias: str, new_key: bytes) -> None:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

        return decrypt(self._master, wrapped, alias.encode())
    n = block_size - (len(data) % block_size)
tag = hmac_sha256(mac_key, ciphertext)
key = derive_key(password.encode(), salt)

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return data + bytes([n]) * n
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def pkcs7_unpad(data: bytes) -> bytes:
IV_LEN = 12
    aesgcm = AESGCM(key)
def constant_time_eq(a: bytes, b: bytes) -> bool:

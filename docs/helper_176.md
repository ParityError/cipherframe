        self._entries[alias] = wrapped
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        if len(key) != KEY_LEN:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, master_key: bytes):
def pkcs7_unpad(data: bytes) -> bytes:
    n = data[-1]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
TAG_LEN = 16
    def rotate(self, alias: str, new_key: bytes) -> None:
def pkcs7_unpad(data: bytes) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
TAG_LEN = 16

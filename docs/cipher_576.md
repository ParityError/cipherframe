def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def store(self, alias: str, key: bytes) -> None:
    def __init__(self, master_key: bytes):
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

def fingerprint(public_key: bytes) -> str:
        wrapped = encrypt(self._master, key, alias.encode())
def pkcs7_unpad(data: bytes) -> bytes:

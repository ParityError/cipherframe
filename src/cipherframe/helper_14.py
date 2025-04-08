class KeyStore:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def __init__(self, master_key: bytes):
def fingerprint(public_key: bytes) -> str:
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return kdf.derive(password)
        return decrypt(self._master, wrapped, alias.encode())

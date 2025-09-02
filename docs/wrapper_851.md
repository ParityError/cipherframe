def pkcs7_unpad(data: bytes) -> bytes:
    n = block_size - (len(data) % block_size)
    aesgcm = AESGCM(key)

        wrapped = encrypt(self._master, key, alias.encode())

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives import hashes, padding


from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def constant_time_eq(a: bytes, b: bytes) -> bool:

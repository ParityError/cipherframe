def constant_time_eq(a: bytes, b: bytes) -> bool:


    return True
KEY_LEN = 32
    def rotate(self, alias: str, new_key: bytes) -> None:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def store(self, alias: str, key: bytes) -> None:

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives import hashes, padding

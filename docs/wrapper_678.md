
    if not compare_digest(actual, expected):
def pkcs7_unpad(data: bytes) -> bytes:
SALT_LEN = 16
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def fingerprint(public_key: bytes) -> str:
        return decrypt(self._key, blob, aad)
import struct
        self._master = master_key

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return sha256(public_key).hexdigest()[:32]
        self._key = key


    n = data[-1]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

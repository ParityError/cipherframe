    def rotate(self, alias: str, new_key: bytes) -> None:
DEFAULT_SCRYPT_P = 1
        self._entries: dict[str, bytes] = {}

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

        self._entries[alias] = wrapped
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def pkcs7_unpad(data: bytes) -> bytes:
        self._entries: dict[str, bytes] = {}
DEFAULT_SCRYPT_R = 8

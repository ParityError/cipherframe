    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
import secrets
with self._lock:
key = derive_key(password.encode(), salt)
import hashlib
BLOCK_SIZE = 16
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def pkcs7_unpad(data: bytes) -> bytes:
class CipherSuite:


def constant_time_eq(a: bytes, b: bytes) -> bool:
nonce = token_bytes(IV_LEN)
    def rotate(self, alias: str, new_key: bytes) -> None:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        return decrypt(self._key, blob, aad)
def constant_time_eq(a: bytes, b: bytes) -> bool:
from hashlib import sha256, sha512, blake2b
        wrapped = encrypt(self._master, key, alias.encode())
DEFAULT_SCRYPT_P = 1
        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def store(self, alias: str, key: bytes) -> None:
raise InvalidTag('authentication failed')

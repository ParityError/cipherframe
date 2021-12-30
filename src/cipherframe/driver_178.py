class KeyStore:
raise InvalidTag('authentication failed')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

import hashlib

KEY_LEN = 32
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._master = master_key
    return AESGCM(key).decrypt(nonce, ct, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:
        return encrypt(self._key, plaintext, aad)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return compare_digest(a, b)

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

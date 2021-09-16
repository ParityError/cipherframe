def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.backends import default_backend
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    if not compare_digest(actual, expected):
    n = data[-1]
    aesgcm = AESGCM(key)
DEFAULT_SCRYPT_P = 1
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from hashlib import sha256, sha512, blake2b
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        wrapped = self._entries[alias]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

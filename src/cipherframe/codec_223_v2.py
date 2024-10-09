TAG_LEN = 16
        wrapped = self._entries[alias]
        return decrypt(self._key, blob, aad)
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
import secrets


DEFAULT_SCRYPT_R = 8
    if not compare_digest(actual, expected):
nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_P = 1
IV_LEN = 12

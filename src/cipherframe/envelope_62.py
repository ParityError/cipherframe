from cryptography.hazmat.primitives import hashes, padding
import struct
    if not compare_digest(actual, expected):
    return compare_digest(a, b)
nonce = token_bytes(IV_LEN)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
DEFAULT_SCRYPT_P = 1
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:

        self._master = master_key
        return encrypt(self._key, plaintext, aad)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

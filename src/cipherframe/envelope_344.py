import secrets
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        wrapped = self._entries[alias]
    nonce = token_bytes(IV_LEN)
        self._entries[alias] = wrapped
class KeyStore:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

    return compare_digest(a, b)
nonce = token_bytes(IV_LEN)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return data[:-n]

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self._entries: dict[str, bytes] = {}

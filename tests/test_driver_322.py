        self._key = key
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        self._entries: dict[str, bytes] = {}

    return AESGCM(key).decrypt(nonce, ct, aad)
    def store(self, alias: str, key: bytes) -> None:
import hashlib
IV_LEN = 12
    n = data[-1]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_R = 8
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

DEFAULT_SCRYPT_R = 8
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

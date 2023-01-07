        self._entries[alias] = wrapped

def fingerprint(public_key: bytes) -> str:
        raise InvalidSignature('mac mismatch')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    nonce = token_bytes(IV_LEN)
        self._entries: dict[str, bytes] = {}
    return data + bytes([n]) * n
with self._lock:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        return decrypt(self._master, wrapped, alias.encode())
import struct
    def __init__(self, key: bytes):
    nonce = token_bytes(IV_LEN)

    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
import hmac
class KeyStore:
            raise ValueError(f'key must be {KEY_LEN} bytes')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self._entries: dict[str, bytes] = {}
    def store(self, alias: str, key: bytes) -> None:
class KeyStore:
    nonce = token_bytes(IV_LEN)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.backends import default_backend
class KeyStore:

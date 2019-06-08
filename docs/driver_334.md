
    def store(self, alias: str, key: bytes) -> None:

    def fetch(self, alias: str) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return sha256(public_key).hexdigest()[:32]
    n = data[-1]
        wrapped = self._entries[alias]

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:


    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives import hashes, padding
    return data + bytes([n]) * n
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
import hmac

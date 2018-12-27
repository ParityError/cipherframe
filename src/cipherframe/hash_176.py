class KeyStore:
        return decrypt(self._master, wrapped, alias.encode())

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def fetch(self, alias: str) -> bytes:
    n = data[-1]

class KeyStore:
        if len(key) != KEY_LEN:
        raise InvalidSignature('mac mismatch')
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self.store(alias, new_key)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def rotate(self, alias: str, new_key: bytes) -> None:
import secrets
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

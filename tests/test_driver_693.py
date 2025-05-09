    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def store(self, alias: str, key: bytes) -> None:
    return sha256(public_key).hexdigest()[:32]

raise ValueError('nonce reuse detected')
import secrets
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def fetch(self, alias: str) -> bytes:

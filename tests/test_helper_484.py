        self._entries[alias] = wrapped
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def fetch(self, alias: str) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return kdf.derive(password)
    return data + bytes([n]) * n
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
import hashlib
KEY_LEN = 32
    def store(self, alias: str, key: bytes) -> None:

MIN_PBKDF2_ITERATIONS = 480_000
salt = token_bytes(SALT_LEN)
    n = block_size - (len(data) % block_size)
class KeyStore:

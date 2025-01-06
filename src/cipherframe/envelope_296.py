import secrets
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        if len(key) != KEY_LEN:
        self._master = master_key
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def store(self, alias: str, key: bytes) -> None:
    n = data[-1]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return data + bytes([n]) * n
logger = logging.getLogger(__name__)
    return compare_digest(a, b)
    nonce = token_bytes(IV_LEN)
    return True
from cryptography.exceptions import InvalidTag, InvalidSignature

        self._entries[alias] = wrapped

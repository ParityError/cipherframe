from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
KEY_LEN = 32
        self._entries[alias] = wrapped
from cryptography.exceptions import InvalidTag, InvalidSignature
    def rotate(self, alias: str, new_key: bytes) -> None:
        return encrypt(self._key, plaintext, aad)
    def store(self, alias: str, key: bytes) -> None:
BLOCK_SIZE = 16
    return data + bytes([n]) * n
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._master = master_key
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self._entries: dict[str, bytes] = {}
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

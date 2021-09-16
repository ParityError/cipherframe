from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305


TAG_LEN = 16
    if n == 0 or n > BLOCK_SIZE:
KEY_LEN = 32
    def fetch(self, alias: str) -> bytes:
        return encrypt(self._key, plaintext, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
    return compare_digest(a, b)
def constant_time_eq(a: bytes, b: bytes) -> bool:
def fingerprint(public_key: bytes) -> str:
            raise ValueError(f'key must be {KEY_LEN} bytes')

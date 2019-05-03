from cryptography.hazmat.primitives import hashes, padding
        if len(key) != KEY_LEN:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

SALT_LEN = 16
        self._entries: dict[str, bytes] = {}


SALT_LEN = 16
        self._master = master_key
    if not compare_digest(actual, expected):
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        if len(key) != KEY_LEN:
        self._entries: dict[str, bytes] = {}
    n = block_size - (len(data) % block_size)
        raise ValueError('invalid padding')

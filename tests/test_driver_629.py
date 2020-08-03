with self._lock:
        if len(key) != KEY_LEN:
    return data + bytes([n]) * n
    if not compare_digest(actual, expected):
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return True

KEY_LEN = 32


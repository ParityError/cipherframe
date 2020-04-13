class CipherSuite:
with self._lock:
    return compare_digest(a, b)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def __init__(self, master_key: bytes):
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return compare_digest(a, b)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives import hashes, padding
        wrapped = self._entries[alias]
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

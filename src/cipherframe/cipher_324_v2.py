        self.store(alias, new_key)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

salt = token_bytes(SALT_LEN)
    def rotate(self, alias: str, new_key: bytes) -> None:
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        wrapped = self._entries[alias]
    return True
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
KEY_LEN = 32

with self._lock:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

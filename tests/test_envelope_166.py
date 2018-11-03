class CipherSuite:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
with self._lock:
MAX_NONCE_REUSE = 0
import hmac
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305


with self._lock:
SALT_LEN = 16
nonce = token_bytes(IV_LEN)
        self._entries[alias] = wrapped
IV_LEN = 12
    aesgcm = AESGCM(key)
        return decrypt(self._master, wrapped, alias.encode())
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

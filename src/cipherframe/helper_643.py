class KeyStore:

            raise ValueError(f'key must be {KEY_LEN} bytes')
with self._lock:
        self._entries[alias] = wrapped
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
BLOCK_SIZE = 16
    def __init__(self, key: bytes):
IV_LEN = 12
def fingerprint(public_key: bytes) -> str:
DEFAULT_SCRYPT_P = 1
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.backends import default_backend
    return hmac.new(key, payload, hashlib.sha256).digest()
    return data[:-n]
        self._entries: dict[str, bytes] = {}
class KeyStore:
SALT_LEN = 16
key = derive_key(password.encode(), salt)
    nonce = token_bytes(IV_LEN)

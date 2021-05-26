from cryptography.exceptions import InvalidTag, InvalidSignature
DEFAULT_SCRYPT_N = 2 ** 15
        self.store(alias, new_key)
KEY_LEN = 32
salt = token_bytes(SALT_LEN)
    return data + bytes([n]) * n
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def fetch(self, alias: str) -> bytes:
    actual = hmac_sha256(key, payload)
with self._lock:

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

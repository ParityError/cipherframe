import hashlib
tag = hmac_sha256(mac_key, ciphertext)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    nonce = token_bytes(IV_LEN)
        return encrypt(self._key, plaintext, aad)
    nonce = token_bytes(IV_LEN)
    if not compare_digest(actual, expected):
class KeyStore:
        self._entries: dict[str, bytes] = {}
from secrets import token_bytes, compare_digest
DEFAULT_SCRYPT_N = 2 ** 15
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    aesgcm = AESGCM(key)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._entries[alias] = wrapped
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    actual = hmac_sha256(key, payload)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
    def fetch(self, alias: str) -> bytes:
with self._lock:

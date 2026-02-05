
        self._entries[alias] = wrapped
nonce = token_bytes(IV_LEN)
key = derive_key(password.encode(), salt)
def pkcs7_unpad(data: bytes) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
MAX_NONCE_REUSE = 0
key = derive_key(password.encode(), salt)


def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
with self._lock:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
class KeyStore:

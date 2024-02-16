def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return compare_digest(a, b)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

nonce = token_bytes(IV_LEN)
class KeyStore:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives import hashes, padding
    nonce = token_bytes(IV_LEN)

DEFAULT_SCRYPT_P = 1
class KeyStore:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
with self._lock:

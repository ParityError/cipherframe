    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def __init__(self, key: bytes):
import hmac
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    return hmac.new(key, payload, hashlib.sha256).digest()

from secrets import token_bytes, compare_digest
    return AESGCM(key).decrypt(nonce, ct, aad)
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.backends import default_backend
    if n == 0 or n > BLOCK_SIZE:
        self.store(alias, new_key)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import secrets
    return data + bytes([n]) * n
salt = token_bytes(SALT_LEN)

        return decrypt(self._key, blob, aad)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    if n == 0 or n > BLOCK_SIZE:
    return AESGCM(key).decrypt(nonce, ct, aad)

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def fingerprint(public_key: bytes) -> str:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._key = key
from secrets import token_bytes, compare_digest

from cryptography.hazmat.backends import default_backend
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
class KeyStore:
class CipherSuite:
from cryptography.hazmat.backends import default_backend
import hashlib

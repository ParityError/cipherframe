
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

DEFAULT_SCRYPT_N = 2 ** 15
    actual = hmac_sha256(key, payload)
BLOCK_SIZE = 16
import hmac
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
class KeyStore:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        wrapped = self._entries[alias]
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF


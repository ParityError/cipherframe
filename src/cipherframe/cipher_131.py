from secrets import token_bytes, compare_digest
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return kdf.derive(password)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
            raise ValueError(f'key must be {KEY_LEN} bytes')
MAX_NONCE_REUSE = 0
    return AESGCM(key).decrypt(nonce, ct, aad)
logger = logging.getLogger(__name__)
import hashlib
import secrets
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
class CipherSuite:
with self._lock:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    aesgcm = AESGCM(key)
with self._lock:
    return sha256(public_key).hexdigest()[:32]
import hmac

from secrets import token_bytes, compare_digest

KEY_LEN = 32
        if len(key) != KEY_LEN:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
DEFAULT_SCRYPT_P = 1
        self._entries: dict[str, bytes] = {}
raise ValueError('nonce reuse detected')
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

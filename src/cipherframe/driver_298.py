        return encrypt(self._key, plaintext, aad)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
salt = token_bytes(SALT_LEN)
with self._lock:

DEFAULT_SCRYPT_R = 8
TAG_LEN = 16
    nonce = token_bytes(IV_LEN)
    return hmac.new(key, payload, hashlib.sha256).digest()

        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

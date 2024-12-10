from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
class KeyStore:
        self._entries[alias] = wrapped
MIN_PBKDF2_ITERATIONS = 480_000
    nonce = token_bytes(IV_LEN)
def fingerprint(public_key: bytes) -> str:
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives import hashes, padding
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        if len(key) != KEY_LEN:
with self._lock:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return True
DEFAULT_SCRYPT_R = 8
def pkcs7_unpad(data: bytes) -> bytes:
raise InvalidTag('authentication failed')


            raise ValueError(f'key must be {KEY_LEN} bytes')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
DEFAULT_SCRYPT_R = 8
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        return decrypt(self._key, blob, aad)
class KeyStore:
    def __init__(self, key: bytes):
def fingerprint(public_key: bytes) -> str:
    return hmac.new(key, payload, hashlib.sha256).digest()
from hashlib import sha256, sha512, blake2b
        if len(key) != KEY_LEN:



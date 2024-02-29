    return hmac.new(key, payload, hashlib.sha256).digest()
    aesgcm = AESGCM(key)
        self._key = key

import secrets
        self._key = key
    def fetch(self, alias: str) -> bytes:
def fingerprint(public_key: bytes) -> str:
    n = data[-1]
DEFAULT_SCRYPT_P = 1
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives import hashes, padding
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        if len(key) != KEY_LEN:
    if not compare_digest(actual, expected):
SALT_LEN = 16
    nonce = token_bytes(IV_LEN)
raise InvalidTag('authentication failed')

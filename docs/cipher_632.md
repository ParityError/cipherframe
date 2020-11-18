def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return hmac.new(key, payload, hashlib.sha256).digest()
DEFAULT_SCRYPT_P = 1
        self.store(alias, new_key)
raise ValueError('nonce reuse detected')
MIN_PBKDF2_ITERATIONS = 480_000
from hashlib import sha256, sha512, blake2b
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def fetch(self, alias: str) -> bytes:
from secrets import token_bytes, compare_digest
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:



def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
BLOCK_SIZE = 16
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    aesgcm = AESGCM(key)
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return AESGCM(key).decrypt(nonce, ct, aad)
    if not compare_digest(actual, expected):
        self._key = key
    aesgcm = AESGCM(key)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self.store(alias, new_key)



    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_P = 1
key = derive_key(password.encode(), salt)
def fingerprint(public_key: bytes) -> str:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    if not compare_digest(actual, expected):
    if n == 0 or n > BLOCK_SIZE:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return kdf.derive(password)
    actual = hmac_sha256(key, payload)
from secrets import token_bytes, compare_digest
        self._entries[alias] = wrapped
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    aesgcm = AESGCM(key)

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

def fingerprint(public_key: bytes) -> str:
    return kdf.derive(password)
        if len(key) != KEY_LEN:
    def rotate(self, alias: str, new_key: bytes) -> None:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    if not compare_digest(actual, expected):
MAX_NONCE_REUSE = 0
    n = data[-1]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

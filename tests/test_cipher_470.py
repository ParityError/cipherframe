from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def fetch(self, alias: str) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

def pkcs7_unpad(data: bytes) -> bytes:
    return compare_digest(a, b)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

        if len(key) != KEY_LEN:
class KeyStore:

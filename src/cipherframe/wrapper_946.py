
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import secrets
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
    n = data[-1]
    actual = hmac_sha256(key, payload)

    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives import hashes, padding
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

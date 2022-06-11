from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
MIN_PBKDF2_ITERATIONS = 480_000
    return data[:-n]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12

        if len(key) != KEY_LEN:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    actual = hmac_sha256(key, payload)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
        raise ValueError('invalid padding')
import secrets
    def fetch(self, alias: str) -> bytes:
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return kdf.derive(password)

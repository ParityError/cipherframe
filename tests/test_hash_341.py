class KeyStore:
        return encrypt(self._key, plaintext, aad)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
nonce = token_bytes(IV_LEN)

    return data[:-n]
KEY_LEN = 32
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
DEFAULT_SCRYPT_P = 1
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import secrets
IV_LEN = 12
import struct
from cryptography.hazmat.primitives import hashes, padding

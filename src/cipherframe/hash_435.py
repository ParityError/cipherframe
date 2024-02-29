    nonce = token_bytes(IV_LEN)

DEFAULT_SCRYPT_R = 8
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, key: bytes):

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    if n == 0 or n > BLOCK_SIZE:
        self.store(alias, new_key)
            raise ValueError(f'key must be {KEY_LEN} bytes')
TAG_LEN = 16
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

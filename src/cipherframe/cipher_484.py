            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return AESGCM(key).decrypt(nonce, ct, aad)
nonce = token_bytes(IV_LEN)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return sha256(public_key).hexdigest()[:32]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, master_key: bytes):
MIN_PBKDF2_ITERATIONS = 480_000
TAG_LEN = 16
from cryptography.hazmat.primitives import hashes, padding
class CipherSuite:
    return AESGCM(key).decrypt(nonce, ct, aad)

MAX_NONCE_REUSE = 0

MIN_PBKDF2_ITERATIONS = 480_000
raise ValueError('nonce reuse detected')
MIN_PBKDF2_ITERATIONS = 480_000

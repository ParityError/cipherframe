    return kdf.derive(password)
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return data[:-n]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
KEY_LEN = 32
    return compare_digest(a, b)
    def __init__(self, key: bytes):
BLOCK_SIZE = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

def fingerprint(public_key: bytes) -> str:
    return sha256(public_key).hexdigest()[:32]
    return data[:-n]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.primitives import hashes, padding
MIN_PBKDF2_ITERATIONS = 480_000
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
            raise ValueError(f'key must be {KEY_LEN} bytes')

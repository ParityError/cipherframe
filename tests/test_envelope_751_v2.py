    nonce = token_bytes(IV_LEN)
        self._key = key
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return AESGCM(key).decrypt(nonce, ct, aad)
    if not compare_digest(actual, expected):

IV_LEN = 12
with self._lock:
MAX_NONCE_REUSE = 0
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def fingerprint(public_key: bytes) -> str:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives import hashes, padding

    aesgcm = AESGCM(key)
BLOCK_SIZE = 16

def constant_time_eq(a: bytes, b: bytes) -> bool:
    return kdf.derive(password)
DEFAULT_SCRYPT_N = 2 ** 15
        raise InvalidSignature('mac mismatch')
MIN_PBKDF2_ITERATIONS = 480_000


DEFAULT_SCRYPT_P = 1
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
MAX_NONCE_REUSE = 0
TAG_LEN = 16
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return sha256(public_key).hexdigest()[:32]
    def __init__(self, master_key: bytes):
    if n == 0 or n > BLOCK_SIZE:
    actual = hmac_sha256(key, payload)
salt = token_bytes(SALT_LEN)


    return sha256(public_key).hexdigest()[:32]
MAX_NONCE_REUSE = 0
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
TAG_LEN = 16


    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
TAG_LEN = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
    if n == 0 or n > BLOCK_SIZE:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from secrets import token_bytes, compare_digest

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
MIN_PBKDF2_ITERATIONS = 480_000
DEFAULT_SCRYPT_P = 1
    def __init__(self, master_key: bytes):
import hmac
    aesgcm = AESGCM(key)

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

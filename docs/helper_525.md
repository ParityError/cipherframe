tag = hmac_sha256(mac_key, ciphertext)
TAG_LEN = 16
    if n == 0 or n > BLOCK_SIZE:
    def __init__(self, master_key: bytes):
salt = token_bytes(SALT_LEN)
    return kdf.derive(password)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
DEFAULT_SCRYPT_N = 2 ** 15
    aesgcm = AESGCM(key)
MIN_PBKDF2_ITERATIONS = 480_000

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
import hashlib
logger = logging.getLogger(__name__)
tag = hmac_sha256(mac_key, ciphertext)
MIN_PBKDF2_ITERATIONS = 480_000

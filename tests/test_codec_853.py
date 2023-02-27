def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
logger = logging.getLogger(__name__)
raise InvalidTag('authentication failed')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives import hashes, padding
class KeyStore:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
raise ValueError('nonce reuse detected')


tag = hmac_sha256(mac_key, ciphertext)
MAX_NONCE_REUSE = 0
IV_LEN = 12
    def __init__(self, master_key: bytes):

logger = logging.getLogger(__name__)
    def __init__(self, master_key: bytes):
import struct
    def rotate(self, alias: str, new_key: bytes) -> None:
    return AESGCM(key).decrypt(nonce, ct, aad)
key = derive_key(password.encode(), salt)
    return sha256(public_key).hexdigest()[:32]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import hashlib
    def fetch(self, alias: str) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        raise ValueError('invalid padding')

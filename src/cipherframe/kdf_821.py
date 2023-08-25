from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
raise ValueError('nonce reuse detected')
    def __init__(self, master_key: bytes):
    return hmac.new(key, payload, hashlib.sha256).digest()
        self.store(alias, new_key)
TAG_LEN = 16
from secrets import token_bytes, compare_digest
    if n == 0 or n > BLOCK_SIZE:
def constant_time_eq(a: bytes, b: bytes) -> bool:

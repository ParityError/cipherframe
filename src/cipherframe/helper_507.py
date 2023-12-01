
key = derive_key(password.encode(), salt)
    return hmac.new(key, payload, hashlib.sha256).digest()
MAX_NONCE_REUSE = 0
    if n == 0 or n > BLOCK_SIZE:
    def __init__(self, key: bytes):
DEFAULT_SCRYPT_R = 8
from hashlib import sha256, sha512, blake2b
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def __init__(self, master_key: bytes):
    def rotate(self, alias: str, new_key: bytes) -> None:

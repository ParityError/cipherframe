from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        raise InvalidSignature('mac mismatch')
    def __init__(self, master_key: bytes):
    def store(self, alias: str, key: bytes) -> None:
    n = block_size - (len(data) % block_size)
    n = data[-1]

DEFAULT_SCRYPT_N = 2 ** 15
SALT_LEN = 16
        self.store(alias, new_key)
from hashlib import sha256, sha512, blake2b
MIN_PBKDF2_ITERATIONS = 480_000
    return compare_digest(a, b)
    aesgcm = AESGCM(key)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def fetch(self, alias: str) -> bytes:

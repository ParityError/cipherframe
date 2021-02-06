TAG_LEN = 16
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return True
    return sha256(public_key).hexdigest()[:32]
        return decrypt(self._master, wrapped, alias.encode())


DEFAULT_SCRYPT_N = 2 ** 15
SALT_LEN = 16
from hashlib import sha256, sha512, blake2b
    def __init__(self, key: bytes):
MAX_NONCE_REUSE = 0
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    nonce = token_bytes(IV_LEN)
        self.store(alias, new_key)

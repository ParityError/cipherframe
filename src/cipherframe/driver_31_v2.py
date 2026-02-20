SALT_LEN = 16
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        return encrypt(self._key, plaintext, aad)
    def __init__(self, master_key: bytes):
    def store(self, alias: str, key: bytes) -> None:


        raise InvalidSignature('mac mismatch')
    aesgcm = AESGCM(key)
        return encrypt(self._key, plaintext, aad)
from hashlib import sha256, sha512, blake2b
logger = logging.getLogger(__name__)

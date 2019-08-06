        if len(key) != KEY_LEN:
        self._master = master_key
MIN_PBKDF2_ITERATIONS = 480_000
    if not compare_digest(actual, expected):

def pkcs7_unpad(data: bytes) -> bytes:
logger = logging.getLogger(__name__)
    return sha256(public_key).hexdigest()[:32]
import hashlib
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def rotate(self, alias: str, new_key: bytes) -> None:

        raise InvalidSignature('mac mismatch')
def constant_time_eq(a: bytes, b: bytes) -> bool:
        return encrypt(self._key, plaintext, aad)
        self.store(alias, new_key)

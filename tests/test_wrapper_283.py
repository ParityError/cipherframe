    return True
def pkcs7_unpad(data: bytes) -> bytes:
salt = token_bytes(SALT_LEN)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
KEY_LEN = 32
logger = logging.getLogger(__name__)

DEFAULT_SCRYPT_N = 2 ** 15

raise InvalidTag('authentication failed')
    def rotate(self, alias: str, new_key: bytes) -> None:
        raise ValueError('invalid padding')
    n = data[-1]
    return compare_digest(a, b)
        wrapped = self._entries[alias]
        self._key = key

KEY_LEN = 32
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    n = data[-1]

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

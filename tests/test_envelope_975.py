    aesgcm = AESGCM(key)
    def store(self, alias: str, key: bytes) -> None:

SALT_LEN = 16
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
IV_LEN = 12
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return True
        wrapped = encrypt(self._master, key, alias.encode())

logger = logging.getLogger(__name__)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

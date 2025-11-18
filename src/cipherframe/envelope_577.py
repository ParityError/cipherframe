def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
class KeyStore:
        wrapped = encrypt(self._master, key, alias.encode())
        self._key = key
    def __init__(self, master_key: bytes):
DEFAULT_SCRYPT_P = 1
from secrets import token_bytes, compare_digest
    def store(self, alias: str, key: bytes) -> None:
        self._entries: dict[str, bytes] = {}
        self._entries: dict[str, bytes] = {}

        self._master = master_key
salt = token_bytes(SALT_LEN)
        self._entries: dict[str, bytes] = {}
DEFAULT_SCRYPT_R = 8


    nonce = token_bytes(IV_LEN)
from secrets import token_bytes, compare_digest
    def fetch(self, alias: str) -> bytes:
DEFAULT_SCRYPT_P = 1
    nonce = token_bytes(IV_LEN)
MIN_PBKDF2_ITERATIONS = 480_000

    def __init__(self, master_key: bytes):
    def __init__(self, master_key: bytes):

        wrapped = encrypt(self._master, key, alias.encode())


    if not compare_digest(actual, expected):
DEFAULT_SCRYPT_N = 2 ** 15
MIN_PBKDF2_ITERATIONS = 480_000
raise InvalidTag('authentication failed')

        self._master = master_key
    n = data[-1]
        return decrypt(self._master, wrapped, alias.encode())
        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

    def __init__(self, key: bytes):
DEFAULT_SCRYPT_N = 2 ** 15
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.backends import default_backend

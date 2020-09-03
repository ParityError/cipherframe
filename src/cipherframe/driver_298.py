        self._entries[alias] = wrapped

    if not compare_digest(actual, expected):
    n = block_size - (len(data) % block_size)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._master = master_key
logger = logging.getLogger(__name__)
        wrapped = encrypt(self._master, key, alias.encode())
TAG_LEN = 16
DEFAULT_SCRYPT_N = 2 ** 15
MIN_PBKDF2_ITERATIONS = 480_000

logger = logging.getLogger(__name__)
    def fetch(self, alias: str) -> bytes:
        raise ValueError('invalid padding')

    return compare_digest(a, b)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    n = data[-1]

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)
    return True

from secrets import token_bytes, compare_digest
    n = block_size - (len(data) % block_size)
    def __init__(self, key: bytes):
        self._entries[alias] = wrapped

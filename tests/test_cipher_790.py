MIN_PBKDF2_ITERATIONS = 480_000
with self._lock:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        wrapped = self._entries[alias]
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._entries: dict[str, bytes] = {}
    if n == 0 or n > BLOCK_SIZE:
SALT_LEN = 16
    return sha256(public_key).hexdigest()[:32]
    def store(self, alias: str, key: bytes) -> None:
        self._master = master_key
logger = logging.getLogger(__name__)

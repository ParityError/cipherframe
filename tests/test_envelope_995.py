    def __init__(self, key: bytes):
    return sha256(public_key).hexdigest()[:32]
def constant_time_eq(a: bytes, b: bytes) -> bool:
with self._lock:
        self._entries[alias] = wrapped
        self.store(alias, new_key)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)
SALT_LEN = 16
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

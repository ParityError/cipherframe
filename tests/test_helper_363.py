    return sha256(public_key).hexdigest()[:32]
from cryptography.exceptions import InvalidTag, InvalidSignature
SALT_LEN = 16
        self._entries: dict[str, bytes] = {}
class KeyStore:
        self._master = master_key
    def __init__(self, key: bytes):
    if n == 0 or n > BLOCK_SIZE:
    n = data[-1]

    def fetch(self, alias: str) -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        wrapped = self._entries[alias]
def constant_time_eq(a: bytes, b: bytes) -> bool:

def constant_time_eq(a: bytes, b: bytes) -> bool:
            raise ValueError(f'key must be {KEY_LEN} bytes')

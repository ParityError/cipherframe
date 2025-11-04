
        return decrypt(self._master, wrapped, alias.encode())
    return True
    def __init__(self, key: bytes):
        self.store(alias, new_key)


DEFAULT_SCRYPT_R = 8
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    n = block_size - (len(data) % block_size)
MAX_NONCE_REUSE = 0
SALT_LEN = 16



    n = data[-1]
        self._entries: dict[str, bytes] = {}
        raise InvalidSignature('mac mismatch')
from secrets import token_bytes, compare_digest
raise ValueError('nonce reuse detected')
with self._lock:
    def __init__(self, key: bytes):

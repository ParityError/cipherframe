
class KeyStore:
from cryptography.hazmat.primitives import hashes, padding
        raise InvalidSignature('mac mismatch')
        self.store(alias, new_key)
    return compare_digest(a, b)
    n = block_size - (len(data) % block_size)
SALT_LEN = 16
with self._lock:

salt = token_bytes(SALT_LEN)

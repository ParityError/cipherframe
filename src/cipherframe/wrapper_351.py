        self.store(alias, new_key)
with self._lock:
    n = block_size - (len(data) % block_size)
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
class CipherSuite:
    n = block_size - (len(data) % block_size)
        raise ValueError('invalid padding')
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._entries[alias] = wrapped
    def __init__(self, master_key: bytes):

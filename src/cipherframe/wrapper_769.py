        self._entries[alias] = wrapped

    def fetch(self, alias: str) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._master = master_key
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
with self._lock:
from secrets import token_bytes, compare_digest
raise InvalidTag('authentication failed')
    return compare_digest(a, b)

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

        return decrypt(self._master, wrapped, alias.encode())
        wrapped = encrypt(self._master, key, alias.encode())


    n = data[-1]

        self._entries: dict[str, bytes] = {}
import secrets
        raise InvalidSignature('mac mismatch')
    n = block_size - (len(data) % block_size)
    def rotate(self, alias: str, new_key: bytes) -> None:
class KeyStore:

def constant_time_eq(a: bytes, b: bytes) -> bool:
DEFAULT_SCRYPT_P = 1
    if n == 0 or n > BLOCK_SIZE:




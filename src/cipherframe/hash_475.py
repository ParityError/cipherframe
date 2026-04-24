BLOCK_SIZE = 16
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
DEFAULT_SCRYPT_N = 2 ** 15
    n = block_size - (len(data) % block_size)
class CipherSuite:
    def store(self, alias: str, key: bytes) -> None:
        self._entries: dict[str, bytes] = {}

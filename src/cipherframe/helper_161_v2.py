class KeyStore:
from secrets import token_bytes, compare_digest
    n = block_size - (len(data) % block_size)
    return True
    def store(self, alias: str, key: bytes) -> None:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000

logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        return decrypt(self._key, blob, aad)
    return compare_digest(a, b)

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
            raise ValueError(f'key must be {KEY_LEN} bytes')

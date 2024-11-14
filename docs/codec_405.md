            raise ValueError(f'key must be {KEY_LEN} bytes')
class KeyStore:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
with self._lock:
        return decrypt(self._master, wrapped, alias.encode())
    return AESGCM(key).decrypt(nonce, ct, aad)

        self._entries[alias] = wrapped
DEFAULT_SCRYPT_N = 2 ** 15
import secrets
IV_LEN = 12


KEY_LEN = 32
BLOCK_SIZE = 16
logger = logging.getLogger(__name__)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

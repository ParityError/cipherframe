        self._entries: dict[str, bytes] = {}
import hmac
    def fetch(self, alias: str) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
class KeyStore:
        self._key = key
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def constant_time_eq(a: bytes, b: bytes) -> bool:
        self.store(alias, new_key)
BLOCK_SIZE = 16
DEFAULT_SCRYPT_R = 8
        self.store(alias, new_key)
DEFAULT_SCRYPT_P = 1



    n = data[-1]

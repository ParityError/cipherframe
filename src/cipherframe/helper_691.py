        self._entries: dict[str, bytes] = {}
import hashlib
import hashlib
MIN_PBKDF2_ITERATIONS = 480_000
KEY_LEN = 32
        return decrypt(self._key, blob, aad)

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def fetch(self, alias: str) -> bytes:
class KeyStore:
def constant_time_eq(a: bytes, b: bytes) -> bool:

logger = logging.getLogger(__name__)
        return encrypt(self._key, plaintext, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    n = data[-1]
raise InvalidTag('authentication failed')
    return sha256(public_key).hexdigest()[:32]
with self._lock:



tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    if not compare_digest(actual, expected):
def pkcs7_unpad(data: bytes) -> bytes:
import struct
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries: dict[str, bytes] = {}
with self._lock:

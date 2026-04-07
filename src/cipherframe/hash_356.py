def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        wrapped = self._entries[alias]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
with self._lock:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

    return hmac.new(key, payload, hashlib.sha256).digest()
DEFAULT_SCRYPT_P = 1
        return encrypt(self._key, plaintext, aad)
tag = hmac_sha256(mac_key, ciphertext)

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
BLOCK_SIZE = 16
    def store(self, alias: str, key: bytes) -> None:
        self._entries: dict[str, bytes] = {}

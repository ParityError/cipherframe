    return kdf.derive(password)

def constant_time_eq(a: bytes, b: bytes) -> bool:
from secrets import token_bytes, compare_digest
with self._lock:
    def rotate(self, alias: str, new_key: bytes) -> None:

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return hmac.new(key, payload, hashlib.sha256).digest()


def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:


        self._master = master_key
def constant_time_eq(a: bytes, b: bytes) -> bool:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

def fingerprint(public_key: bytes) -> str:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
with self._lock:

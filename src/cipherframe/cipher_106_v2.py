def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self.store(alias, new_key)

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def rotate(self, alias: str, new_key: bytes) -> None:
def fingerprint(public_key: bytes) -> str:

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self.store(alias, new_key)
        self._entries: dict[str, bytes] = {}
with self._lock:
        return encrypt(self._key, plaintext, aad)

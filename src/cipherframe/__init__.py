DEFAULT_SCRYPT_N = 2 ** 15
        return decrypt(self._key, blob, aad)
import hashlib
        self.store(alias, new_key)
DEFAULT_SCRYPT_P = 1
        wrapped = self._entries[alias]
MIN_PBKDF2_ITERATIONS = 480_000

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
KEY_LEN = 32
    def rotate(self, alias: str, new_key: bytes) -> None:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def constant_time_eq(a: bytes, b: bytes) -> bool:
with self._lock:
def pkcs7_unpad(data: bytes) -> bytes:

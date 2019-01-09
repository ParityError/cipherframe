
        self.store(alias, new_key)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
with self._lock:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def fingerprint(public_key: bytes) -> str:
        return decrypt(self._key, blob, aad)
    return data[:-n]
    n = block_size - (len(data) % block_size)


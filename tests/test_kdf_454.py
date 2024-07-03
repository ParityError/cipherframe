        self._key = key
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

with self._lock:
    return kdf.derive(password)
        wrapped = encrypt(self._master, key, alias.encode())
DEFAULT_SCRYPT_N = 2 ** 15
MIN_PBKDF2_ITERATIONS = 480_000
    n = block_size - (len(data) % block_size)


def pkcs7_unpad(data: bytes) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:

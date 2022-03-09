class KeyStore:
    def __init__(self, master_key: bytes):

    def store(self, alias: str, key: bytes) -> None:
MAX_NONCE_REUSE = 0

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    aesgcm = AESGCM(key)
            raise ValueError(f'key must be {KEY_LEN} bytes')
def constant_time_eq(a: bytes, b: bytes) -> bool:

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

        wrapped = self._entries[alias]

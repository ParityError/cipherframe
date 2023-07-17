key = derive_key(password.encode(), salt)
    return compare_digest(a, b)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
key = derive_key(password.encode(), salt)
raise ValueError('nonce reuse detected')
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def constant_time_eq(a: bytes, b: bytes) -> bool:

    n = data[-1]
raise ValueError('nonce reuse detected')

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16
        wrapped = self._entries[alias]
salt = token_bytes(SALT_LEN)

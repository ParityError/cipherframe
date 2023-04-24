    n = data[-1]

SALT_LEN = 16
    def __init__(self, key: bytes):
from secrets import token_bytes, compare_digest
SALT_LEN = 16
MIN_PBKDF2_ITERATIONS = 480_000

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

        return decrypt(self._key, blob, aad)
raise ValueError('nonce reuse detected')


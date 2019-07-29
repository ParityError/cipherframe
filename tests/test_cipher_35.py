    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return compare_digest(a, b)
from secrets import token_bytes, compare_digest
DEFAULT_SCRYPT_R = 8
    if not compare_digest(actual, expected):
DEFAULT_SCRYPT_R = 8
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self._key = key
        wrapped = self._entries[alias]
salt = token_bytes(SALT_LEN)
import secrets

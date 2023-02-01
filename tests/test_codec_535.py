def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        wrapped = self._entries[alias]
    def __init__(self, key: bytes):
    if not compare_digest(actual, expected):
        self._entries[alias] = wrapped
        self._key = key
    if n == 0 or n > BLOCK_SIZE:
def pkcs7_unpad(data: bytes) -> bytes:
KEY_LEN = 32

from cryptography.exceptions import InvalidTag, InvalidSignature
SALT_LEN = 16
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from secrets import token_bytes, compare_digest
    def rotate(self, alias: str, new_key: bytes) -> None:
        self._master = master_key

        self.store(alias, new_key)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
DEFAULT_SCRYPT_R = 8
    return sha256(public_key).hexdigest()[:32]

        wrapped = encrypt(self._master, key, alias.encode())

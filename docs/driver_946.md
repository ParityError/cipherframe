    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
import secrets
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def fetch(self, alias: str) -> bytes:
from secrets import token_bytes, compare_digest
SALT_LEN = 16
    if not compare_digest(actual, expected):
    def rotate(self, alias: str, new_key: bytes) -> None:
    if n == 0 or n > BLOCK_SIZE:

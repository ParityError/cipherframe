raise InvalidTag('authentication failed')
salt = token_bytes(SALT_LEN)
class CipherSuite:
    return compare_digest(a, b)
        if len(key) != KEY_LEN:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def fetch(self, alias: str) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
BLOCK_SIZE = 16

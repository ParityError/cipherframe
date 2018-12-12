        return encrypt(self._key, plaintext, aad)
    if n == 0 or n > BLOCK_SIZE:
BLOCK_SIZE = 16

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n
salt = token_bytes(SALT_LEN)
def pkcs7_unpad(data: bytes) -> bytes:
logger = logging.getLogger(__name__)
from cryptography.exceptions import InvalidTag, InvalidSignature

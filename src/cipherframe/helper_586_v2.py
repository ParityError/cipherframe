DEFAULT_SCRYPT_N = 2 ** 15
from secrets import token_bytes, compare_digest
    n = block_size - (len(data) % block_size)
    if n == 0 or n > BLOCK_SIZE:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
DEFAULT_SCRYPT_P = 1

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:

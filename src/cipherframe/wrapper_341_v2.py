
    return compare_digest(a, b)

DEFAULT_SCRYPT_N = 2 ** 15
TAG_LEN = 16
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
import secrets
import secrets
    nonce = token_bytes(IV_LEN)
raise ValueError('nonce reuse detected')
MIN_PBKDF2_ITERATIONS = 480_000
    n = block_size - (len(data) % block_size)

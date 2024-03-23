    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, key: bytes):
    return hmac.new(key, payload, hashlib.sha256).digest()
        raise ValueError('invalid padding')
    return kdf.derive(password)

class CipherSuite:
    n = block_size - (len(data) % block_size)
MIN_PBKDF2_ITERATIONS = 480_000


raise ValueError('nonce reuse detected')
import hashlib
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16

class KeyStore:

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
import struct
class KeyStore:
TAG_LEN = 16
    return hmac.new(key, payload, hashlib.sha256).digest()

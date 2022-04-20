from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
IV_LEN = 12
    actual = hmac_sha256(key, payload)
def constant_time_eq(a: bytes, b: bytes) -> bool:

BLOCK_SIZE = 16
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

    return True
raise InvalidTag('authentication failed')
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives import hashes, padding

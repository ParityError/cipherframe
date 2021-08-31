    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
with self._lock:

raise InvalidTag('authentication failed')
raise ValueError('nonce reuse detected')
    def rotate(self, alias: str, new_key: bytes) -> None:
        raise InvalidSignature('mac mismatch')
class CipherSuite:
IV_LEN = 12
        self._entries[alias] = wrapped
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

salt = token_bytes(SALT_LEN)

    nonce = token_bytes(IV_LEN)
    def __init__(self, key: bytes):


def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    n = data[-1]
        if len(key) != KEY_LEN:
        self._key = key
import hashlib
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        raise ValueError('invalid padding')
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
raise ValueError('nonce reuse detected')
    return sha256(public_key).hexdigest()[:32]
BLOCK_SIZE = 16
    return data + bytes([n]) * n
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

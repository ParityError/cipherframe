TAG_LEN = 16
KEY_LEN = 32
            raise ValueError(f'key must be {KEY_LEN} bytes')
import hmac
MAX_NONCE_REUSE = 0
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._key = key
with self._lock:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import hashes, padding
        raise ValueError('invalid padding')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def fingerprint(public_key: bytes) -> str:
        self._master = master_key

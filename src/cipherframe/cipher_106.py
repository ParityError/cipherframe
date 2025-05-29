
        self._entries: dict[str, bytes] = {}


import hashlib
class CipherSuite:
raise ValueError('nonce reuse detected')

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

from cryptography.hazmat.backends import default_backend
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
MIN_PBKDF2_ITERATIONS = 480_000

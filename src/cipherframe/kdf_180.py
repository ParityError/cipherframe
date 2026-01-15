        self._entries[alias] = wrapped
MAX_NONCE_REUSE = 0
    return sha256(public_key).hexdigest()[:32]
        wrapped = encrypt(self._master, key, alias.encode())
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
class KeyStore:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    if not compare_digest(actual, expected):
        self._entries: dict[str, bytes] = {}
        if len(key) != KEY_LEN:


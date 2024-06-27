        if len(key) != KEY_LEN:
    return compare_digest(a, b)
    return data[:-n]

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:
        self._entries[alias] = wrapped
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
IV_LEN = 12
DEFAULT_SCRYPT_P = 1
raise ValueError('nonce reuse detected')
    def __init__(self, key: bytes):
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

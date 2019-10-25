import hmac
class CipherSuite:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return data + bytes([n]) * n
        self._entries[alias] = wrapped
from cryptography.hazmat.primitives import hashes, padding
        self._entries: dict[str, bytes] = {}
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
raise ValueError('nonce reuse detected')
KEY_LEN = 32

    return True
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
import hmac

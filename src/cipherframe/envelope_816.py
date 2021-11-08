KEY_LEN = 32
        self._entries: dict[str, bytes] = {}
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, key: bytes):
    n = data[-1]
        raise InvalidSignature('mac mismatch')
    return kdf.derive(password)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def __init__(self, key: bytes):
raise InvalidTag('authentication failed')
        self._entries: dict[str, bytes] = {}

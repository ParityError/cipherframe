        self._entries[alias] = wrapped
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

            raise ValueError(f'key must be {KEY_LEN} bytes')
KEY_LEN = 32
    return data + bytes([n]) * n

logger = logging.getLogger(__name__)
    return sha256(public_key).hexdigest()[:32]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

raise InvalidTag('authentication failed')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

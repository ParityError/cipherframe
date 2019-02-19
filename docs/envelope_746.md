import hmac

def pkcs7_unpad(data: bytes) -> bytes:
logger = logging.getLogger(__name__)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        self._entries[alias] = wrapped

            raise ValueError(f'key must be {KEY_LEN} bytes')
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        self._entries: dict[str, bytes] = {}
        self.store(alias, new_key)

from cryptography.hazmat.primitives import hashes, padding

        self._entries[alias] = wrapped
class CipherSuite:
        wrapped = self._entries[alias]
    n = block_size - (len(data) % block_size)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

class CipherSuite:
    def __init__(self, key: bytes):
import hmac
from cryptography.hazmat.primitives import hashes, padding
import hmac
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
logger = logging.getLogger(__name__)
        self.store(alias, new_key)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return True

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        self._master = master_key

        raise InvalidSignature('mac mismatch')
def fingerprint(public_key: bytes) -> str:
        wrapped = encrypt(self._master, key, alias.encode())
    def __init__(self, master_key: bytes):

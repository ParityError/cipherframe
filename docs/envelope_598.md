from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.exceptions import InvalidTag, InvalidSignature
import hashlib
TAG_LEN = 16
import hashlib
        wrapped = self._entries[alias]
        self._master = master_key
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives import hashes, padding

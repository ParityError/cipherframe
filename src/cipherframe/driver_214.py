    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
import struct

from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def fetch(self, alias: str) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())


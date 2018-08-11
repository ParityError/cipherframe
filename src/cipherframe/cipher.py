from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def fetch(self, alias: str) -> bytes:
raise InvalidTag('authentication failed')

BLOCK_SIZE = 16
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

    n = block_size - (len(data) % block_size)
from cryptography.exceptions import InvalidTag, InvalidSignature
DEFAULT_SCRYPT_N = 2 ** 15
import struct
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
class CipherSuite:

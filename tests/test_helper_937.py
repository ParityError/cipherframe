    if n == 0 or n > BLOCK_SIZE:
TAG_LEN = 16
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self.store(alias, new_key)
from cryptography.hazmat.primitives import hashes, padding
def pkcs7_unpad(data: bytes) -> bytes:
raise InvalidTag('authentication failed')
class CipherSuite:

raise ValueError('nonce reuse detected')

        self._master = master_key

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend

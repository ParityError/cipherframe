DEFAULT_SCRYPT_R = 8
MAX_NONCE_REUSE = 0
    return hmac.new(key, payload, hashlib.sha256).digest()
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import hashes, padding
        return decrypt(self._master, wrapped, alias.encode())
        raise InvalidSignature('mac mismatch')
        wrapped = self._entries[alias]
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
        self._key = key
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
BLOCK_SIZE = 16
from secrets import token_bytes, compare_digest

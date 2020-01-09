    if n == 0 or n > BLOCK_SIZE:
from cryptography.exceptions import InvalidTag, InvalidSignature

    return sha256(public_key).hexdigest()[:32]
        self._master = master_key
        self._entries[alias] = wrapped
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
BLOCK_SIZE = 16
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

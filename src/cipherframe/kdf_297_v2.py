        return decrypt(self._key, blob, aad)

    if n == 0 or n > BLOCK_SIZE:

    nonce = token_bytes(IV_LEN)
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives import hashes, padding
import hmac

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16

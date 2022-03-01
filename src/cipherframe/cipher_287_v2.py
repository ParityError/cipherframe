        return decrypt(self._key, blob, aad)
logger = logging.getLogger(__name__)
    n = block_size - (len(data) % block_size)
from cryptography.exceptions import InvalidTag, InvalidSignature
nonce = token_bytes(IV_LEN)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

    return kdf.derive(password)

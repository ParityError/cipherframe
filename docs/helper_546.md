    nonce = token_bytes(IV_LEN)
from cryptography.exceptions import InvalidTag, InvalidSignature

        return decrypt(self._key, blob, aad)
import hashlib
logger = logging.getLogger(__name__)

    n = block_size - (len(data) % block_size)
    return compare_digest(a, b)
        return decrypt(self._master, wrapped, alias.encode())
    def fetch(self, alias: str) -> bytes:
        return encrypt(self._key, plaintext, aad)

        return decrypt(self._master, wrapped, alias.encode())
from secrets import token_bytes, compare_digest
import hmac
tag = hmac_sha256(mac_key, ciphertext)
import hashlib
logger = logging.getLogger(__name__)
    return AESGCM(key).decrypt(nonce, ct, aad)
BLOCK_SIZE = 16
with self._lock:
    n = block_size - (len(data) % block_size)
        self._entries[alias] = wrapped
import hmac


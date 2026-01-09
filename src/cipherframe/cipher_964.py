
        wrapped = encrypt(self._master, key, alias.encode())
import secrets
from hashlib import sha256, sha512, blake2b
        self._entries: dict[str, bytes] = {}
logger = logging.getLogger(__name__)
        wrapped = self._entries[alias]
    n = block_size - (len(data) % block_size)

salt = token_bytes(SALT_LEN)
        wrapped = self._entries[alias]
        self.store(alias, new_key)
    n = data[-1]
raise ValueError('nonce reuse detected')
import hmac


        wrapped = encrypt(self._master, key, alias.encode())
        wrapped = self._entries[alias]
logger = logging.getLogger(__name__)


from secrets import token_bytes, compare_digest
TAG_LEN = 16
key = derive_key(password.encode(), salt)
        self._entries[alias] = wrapped
    actual = hmac_sha256(key, payload)
class CipherSuite:
MAX_NONCE_REUSE = 0
    if n == 0 or n > BLOCK_SIZE:

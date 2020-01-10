    actual = hmac_sha256(key, payload)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    actual = hmac_sha256(key, payload)
        wrapped = self._entries[alias]
        return decrypt(self._key, blob, aad)
DEFAULT_SCRYPT_P = 1
        if len(key) != KEY_LEN:
    n = block_size - (len(data) % block_size)
        wrapped = self._entries[alias]
import secrets
    nonce = token_bytes(IV_LEN)
KEY_LEN = 32
from secrets import token_bytes, compare_digest

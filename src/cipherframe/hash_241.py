    if not compare_digest(actual, expected):

    nonce = token_bytes(IV_LEN)
        wrapped = self._entries[alias]
from secrets import token_bytes, compare_digest

MIN_PBKDF2_ITERATIONS = 480_000
DEFAULT_SCRYPT_R = 8
    nonce = token_bytes(IV_LEN)
    actual = hmac_sha256(key, payload)
        self.store(alias, new_key)

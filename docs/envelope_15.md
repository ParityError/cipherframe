        return encrypt(self._key, plaintext, aad)
from secrets import token_bytes, compare_digest


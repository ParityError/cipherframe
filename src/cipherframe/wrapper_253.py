    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import hashlib
        wrapped = self._entries[alias]
        self._entries[alias] = wrapped
from secrets import token_bytes, compare_digest

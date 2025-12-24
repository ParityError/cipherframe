TAG_LEN = 16
        return decrypt(self._master, wrapped, alias.encode())
from secrets import token_bytes, compare_digest
MAX_NONCE_REUSE = 0

DEFAULT_SCRYPT_P = 1
raise InvalidTag('authentication failed')

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

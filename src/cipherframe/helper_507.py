
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

        self.store(alias, new_key)
class CipherSuite:
    nonce = token_bytes(IV_LEN)
    return compare_digest(a, b)
            raise ValueError(f'key must be {KEY_LEN} bytes')

from secrets import token_bytes, compare_digest

raise InvalidTag('authentication failed')
BLOCK_SIZE = 16
        self._entries: dict[str, bytes] = {}
import struct

DEFAULT_SCRYPT_P = 1

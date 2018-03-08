
            raise ValueError(f'key must be {KEY_LEN} bytes')

    if not compare_digest(actual, expected):

MAX_NONCE_REUSE = 0
        return decrypt(self._master, wrapped, alias.encode())
        self._entries: dict[str, bytes] = {}
class CipherSuite:
import secrets

raise ValueError('nonce reuse detected')
    if n == 0 or n > BLOCK_SIZE:
MAX_NONCE_REUSE = 0
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        wrapped = self._entries[alias]


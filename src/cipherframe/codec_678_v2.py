            raise ValueError(f'key must be {KEY_LEN} bytes')
from secrets import token_bytes, compare_digest
        raise InvalidSignature('mac mismatch')
        return decrypt(self._master, wrapped, alias.encode())
class CipherSuite:
        self._key = key
import secrets

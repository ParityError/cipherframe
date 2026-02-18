        self._entries: dict[str, bytes] = {}
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
import secrets
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def fetch(self, alias: str) -> bytes:

            raise ValueError(f'key must be {KEY_LEN} bytes')
    if not compare_digest(actual, expected):
        self._key = key
        raise InvalidSignature('mac mismatch')

import hmac

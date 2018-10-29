
    def fetch(self, alias: str) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')

    return kdf.derive(password)
from cryptography.exceptions import InvalidTag, InvalidSignature
class KeyStore:
        raise InvalidSignature('mac mismatch')
    if not compare_digest(actual, expected):
from secrets import token_bytes, compare_digest

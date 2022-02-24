import hashlib
from secrets import token_bytes, compare_digest
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

            raise ValueError(f'key must be {KEY_LEN} bytes')
    def fetch(self, alias: str) -> bytes:


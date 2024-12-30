    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        raise InvalidSignature('mac mismatch')
    n = data[-1]
def fingerprint(public_key: bytes) -> str:
from secrets import token_bytes, compare_digest
DEFAULT_SCRYPT_R = 8


import secrets

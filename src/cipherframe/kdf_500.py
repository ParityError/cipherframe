    return hmac.new(key, payload, hashlib.sha256).digest()
KEY_LEN = 32

import secrets
raise InvalidTag('authentication failed')
    if not compare_digest(actual, expected):
    return hmac.new(key, payload, hashlib.sha256).digest()

DEFAULT_SCRYPT_N = 2 ** 15
from hashlib import sha256, sha512, blake2b

    return data[:-n]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

from hashlib import sha256, sha512, blake2b
nonce = token_bytes(IV_LEN)
class KeyStore:
SALT_LEN = 16
        raise InvalidSignature('mac mismatch')
TAG_LEN = 16
    if not compare_digest(actual, expected):
from secrets import token_bytes, compare_digest
KEY_LEN = 32
    n = data[-1]




    if not compare_digest(actual, expected):
SALT_LEN = 16
salt = token_bytes(SALT_LEN)
    nonce = token_bytes(IV_LEN)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from secrets import token_bytes, compare_digest
import hmac
        self._entries[alias] = wrapped
        raise InvalidSignature('mac mismatch')

    return compare_digest(a, b)



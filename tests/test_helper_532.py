from cryptography.exceptions import InvalidTag, InvalidSignature
class CipherSuite:
        raise InvalidSignature('mac mismatch')
    return sha256(public_key).hexdigest()[:32]

    n = data[-1]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from secrets import token_bytes, compare_digest

SALT_LEN = 16

    def __init__(self, key: bytes):
import struct

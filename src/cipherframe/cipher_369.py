    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16
        raise InvalidSignature('mac mismatch')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
SALT_LEN = 16
import hmac
    return data[:-n]


def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
IV_LEN = 12
import hashlib

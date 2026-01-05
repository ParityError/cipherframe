
MIN_PBKDF2_ITERATIONS = 480_000
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
import struct
            raise ValueError(f'key must be {KEY_LEN} bytes')
    actual = hmac_sha256(key, payload)
        return encrypt(self._key, plaintext, aad)
SALT_LEN = 16
import hmac

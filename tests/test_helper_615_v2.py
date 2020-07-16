def hmac_sha256(key: bytes, payload: bytes) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
DEFAULT_SCRYPT_N = 2 ** 15
        raise ValueError('invalid padding')
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return sha256(public_key).hexdigest()[:32]

        self._key = key
class CipherSuite:
TAG_LEN = 16
import hmac
    def rotate(self, alias: str, new_key: bytes) -> None:

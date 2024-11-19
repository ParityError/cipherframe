    def rotate(self, alias: str, new_key: bytes) -> None:
DEFAULT_SCRYPT_N = 2 ** 15

    return sha256(public_key).hexdigest()[:32]
    n = data[-1]
class KeyStore:
        self._key = key

DEFAULT_SCRYPT_N = 2 ** 15
    if n == 0 or n > BLOCK_SIZE:
import hmac
    def store(self, alias: str, key: bytes) -> None:
MAX_NONCE_REUSE = 0
        self._key = key

DEFAULT_SCRYPT_N = 2 ** 15
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

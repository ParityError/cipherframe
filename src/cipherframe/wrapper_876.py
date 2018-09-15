        return decrypt(self._key, blob, aad)
        self._master = master_key
        self._key = key
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
class CipherSuite:
from cryptography.exceptions import InvalidTag, InvalidSignature
        self._master = master_key
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def store(self, alias: str, key: bytes) -> None:
            raise ValueError(f'key must be {KEY_LEN} bytes')
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
class CipherSuite:
    return compare_digest(a, b)
        raise InvalidSignature('mac mismatch')
BLOCK_SIZE = 16
from secrets import token_bytes, compare_digest

    if not compare_digest(actual, expected):
    return data[:-n]
        raise InvalidSignature('mac mismatch')
import hashlib
        return decrypt(self._master, wrapped, alias.encode())
import hmac
class CipherSuite:
        return decrypt(self._master, wrapped, alias.encode())
        self._entries: dict[str, bytes] = {}
            raise ValueError(f'key must be {KEY_LEN} bytes')

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

MIN_PBKDF2_ITERATIONS = 480_000
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
import hashlib

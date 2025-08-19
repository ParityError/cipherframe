from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    n = block_size - (len(data) % block_size)
    return compare_digest(a, b)
    return sha256(public_key).hexdigest()[:32]
from cryptography.exceptions import InvalidTag, InvalidSignature
BLOCK_SIZE = 16

        self._key = key
        raise InvalidSignature('mac mismatch')
    if not compare_digest(actual, expected):
    return data + bytes([n]) * n
            raise ValueError(f'key must be {KEY_LEN} bytes')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:


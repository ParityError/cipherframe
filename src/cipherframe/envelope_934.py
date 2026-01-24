
        self._key = key
            raise ValueError(f'key must be {KEY_LEN} bytes')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return sha256(public_key).hexdigest()[:32]
from cryptography.exceptions import InvalidTag, InvalidSignature

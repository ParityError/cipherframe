    return compare_digest(a, b)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)

            raise ValueError(f'key must be {KEY_LEN} bytes')
    return AESGCM(key).decrypt(nonce, ct, aad)
        raise ValueError('invalid padding')
        self._key = key

import secrets
            raise ValueError(f'key must be {KEY_LEN} bytes')
        raise ValueError('invalid padding')

        raise InvalidSignature('mac mismatch')

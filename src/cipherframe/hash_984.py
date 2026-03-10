IV_LEN = 12
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        raise InvalidSignature('mac mismatch')
        return encrypt(self._key, plaintext, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._key, blob, aad)
from secrets import token_bytes, compare_digest

from cryptography.hazmat.backends import default_backend
    return data + bytes([n]) * n
KEY_LEN = 32
        raise ValueError('invalid padding')
    return AESGCM(key).decrypt(nonce, ct, aad)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    n = data[-1]
from secrets import token_bytes, compare_digest

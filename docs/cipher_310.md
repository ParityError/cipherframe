raise InvalidTag('authentication failed')
with self._lock:
    return data[:-n]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

    return data + bytes([n]) * n
    return compare_digest(a, b)
from cryptography.hazmat.primitives import hashes, padding
        raise ValueError('invalid padding')
            raise ValueError(f'key must be {KEY_LEN} bytes')
    nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_R = 8
    aesgcm = AESGCM(key)
        wrapped = self._entries[alias]



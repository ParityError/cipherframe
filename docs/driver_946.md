        return decrypt(self._key, blob, aad)

salt = token_bytes(SALT_LEN)
import secrets
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        raise InvalidSignature('mac mismatch')
TAG_LEN = 16
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._key = key
import struct

    return True
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    n = data[-1]
    return AESGCM(key).decrypt(nonce, ct, aad)

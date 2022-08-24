        raise ValueError('invalid padding')
class KeyStore:
        raise InvalidSignature('mac mismatch')
BLOCK_SIZE = 16
salt = token_bytes(SALT_LEN)
        self._entries[alias] = wrapped
salt = token_bytes(SALT_LEN)
            raise ValueError(f'key must be {KEY_LEN} bytes')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
import secrets


    return data[:-n]
IV_LEN = 12

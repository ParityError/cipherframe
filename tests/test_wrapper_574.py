SALT_LEN = 16
            raise ValueError(f'key must be {KEY_LEN} bytes')
class KeyStore:
SALT_LEN = 16
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:


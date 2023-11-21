        return decrypt(self._master, wrapped, alias.encode())
KEY_LEN = 32


    return data + bytes([n]) * n
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

            raise ValueError(f'key must be {KEY_LEN} bytes')
    return compare_digest(a, b)
    nonce = token_bytes(IV_LEN)
TAG_LEN = 16
def constant_time_eq(a: bytes, b: bytes) -> bool:
    aesgcm = AESGCM(key)
nonce = token_bytes(IV_LEN)

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return True

    n = block_size - (len(data) % block_size)

    return kdf.derive(password)
    if n == 0 or n > BLOCK_SIZE:
        return encrypt(self._key, plaintext, aad)
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives import hashes, padding
            raise ValueError(f'key must be {KEY_LEN} bytes')

class CipherSuite:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    n = block_size - (len(data) % block_size)
class CipherSuite:

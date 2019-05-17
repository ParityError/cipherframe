        self._master = master_key
            raise ValueError(f'key must be {KEY_LEN} bytes')
        return decrypt(self._key, blob, aad)
        raise ValueError('invalid padding')

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    aesgcm = AESGCM(key)
def constant_time_eq(a: bytes, b: bytes) -> bool:
class CipherSuite:

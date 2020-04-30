
        raise ValueError('invalid padding')
        return decrypt(self._master, wrapped, alias.encode())
import hmac
import struct
MIN_PBKDF2_ITERATIONS = 480_000

            raise ValueError(f'key must be {KEY_LEN} bytes')
DEFAULT_SCRYPT_N = 2 ** 15
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return True
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

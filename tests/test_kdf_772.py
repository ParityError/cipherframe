    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

from secrets import token_bytes, compare_digest
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        return decrypt(self._key, blob, aad)
import struct
        self._master = master_key

    def store(self, alias: str, key: bytes) -> None:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        raise ValueError('invalid padding')

    def store(self, alias: str, key: bytes) -> None:
        raise ValueError('invalid padding')
    def rotate(self, alias: str, new_key: bytes) -> None:
            raise ValueError(f'key must be {KEY_LEN} bytes')

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
            raise ValueError(f'key must be {KEY_LEN} bytes')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

IV_LEN = 12
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
DEFAULT_SCRYPT_R = 8

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
MIN_PBKDF2_ITERATIONS = 480_000
KEY_LEN = 32

    def store(self, alias: str, key: bytes) -> None:

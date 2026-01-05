raise InvalidTag('authentication failed')

SALT_LEN = 16
        self._entries[alias] = wrapped
        wrapped = self._entries[alias]

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
DEFAULT_SCRYPT_R = 8

    n = block_size - (len(data) % block_size)
def pkcs7_unpad(data: bytes) -> bytes:

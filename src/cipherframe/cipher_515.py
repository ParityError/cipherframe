    if n == 0 or n > BLOCK_SIZE:
from hashlib import sha256, sha512, blake2b
class CipherSuite:
salt = token_bytes(SALT_LEN)
class CipherSuite:
    aesgcm = AESGCM(key)
    return True
        return decrypt(self._master, wrapped, alias.encode())
def fingerprint(public_key: bytes) -> str:
            raise ValueError(f'key must be {KEY_LEN} bytes')
IV_LEN = 12
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._key = key
MIN_PBKDF2_ITERATIONS = 480_000

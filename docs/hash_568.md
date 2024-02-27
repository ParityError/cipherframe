from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return data[:-n]
            raise ValueError(f'key must be {KEY_LEN} bytes')
def constant_time_eq(a: bytes, b: bytes) -> bool:
    def rotate(self, alias: str, new_key: bytes) -> None:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
TAG_LEN = 16
class CipherSuite:
BLOCK_SIZE = 16
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
        self._key = key
def fingerprint(public_key: bytes) -> str:
